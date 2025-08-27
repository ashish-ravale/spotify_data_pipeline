import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Default ruleset used by all target nodes with data quality enabled
DEFAULT_DATA_QUALITY_RULESET = """
    Rules = [
        ColumnCount > 0
    ]
"""

# Script generated for node album
album_node1756294033152 = glueContext.create_dynamic_frame.from_options(format_options={"quoteChar": "\"", "withHeader": True, "separator": ","}, connection_type="s3", format="csv", connection_options={"paths": ["s3://data-engineear-ashish-ravale/staging/albums.csv"], "recurse": True}, transformation_ctx="album_node1756294033152")

# Script generated for node artist
artist_node1756294068935 = glueContext.create_dynamic_frame.from_options(format_options={"quoteChar": "\"", "withHeader": True, "separator": ","}, connection_type="s3", format="csv", connection_options={"paths": ["s3://data-engineear-ashish-ravale/staging/artists.csv"], "recurse": True}, transformation_ctx="artist_node1756294068935")

# Script generated for node track
track_node1756294106471 = glueContext.create_dynamic_frame.from_options(format_options={"quoteChar": "\"", "withHeader": True, "separator": ","}, connection_type="s3", format="csv", connection_options={"paths": ["s3://data-engineear-ashish-ravale/staging/track.csv"], "recurse": True}, transformation_ctx="track_node1756294106471")

# Script generated for node artist_and_album
artist_and_album_node1756294549549 = Join.apply(frame1=artist_node1756294068935, frame2=album_node1756294033152, keys1=["id"], keys2=["artist_id"], transformation_ctx="artist_and_album_node1756294549549")

# Script generated for node all table joined
alltablejoined_node1756294612421 = Join.apply(frame1=track_node1756294106471, frame2=artist_and_album_node1756294549549, keys1=["track_id"], keys2=["track_id"], transformation_ctx="alltablejoined_node1756294612421")

# Script generated for node Drop Fields
DropFields_node1756294731654 = DropFields.apply(frame=alltablejoined_node1756294612421, paths=["id", "`.track_id`"], transformation_ctx="DropFields_node1756294731654")

# Script generated for node destination
EvaluateDataQuality().process_rows(frame=DropFields_node1756294731654, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1756294026599", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
destination_node1756294875452 = glueContext.write_dynamic_frame.from_options(frame=DropFields_node1756294731654, connection_type="s3", format="glueparquet", connection_options={"path": "s3://data-engineear-ashish-ravale/data_warehouse/", "partitionKeys": []}, format_options={"compression": "snappy"}, transformation_ctx="destination_node1756294875452")

job.commit()