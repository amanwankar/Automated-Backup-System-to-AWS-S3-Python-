import boto3
import zipfile
import os
from datetime import datetime

BUCKET_NAME = "python-backup-aman"   # change if your bucket name is different
SOURCE_FOLDER = "data"

date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
ZIP_NAME = f"backup_{date}.zip"

def create_backup():
    with zipfile.ZipFile(ZIP_NAME, 'w') as zipf:
        for foldername, subfolders, filenames in os.walk(SOURCE_FOLDER):
            for filename in filenames:
                file_path = os.path.join(foldername, filename)
                zipf.write(file_path)
    print("Backup zip created:", ZIP_NAME)

def upload_to_s3():
    s3 = boto3.client('s3')
    s3.upload_file(ZIP_NAME, BUCKET_NAME, ZIP_NAME)
    print("Backup uploaded to S3 successfully")

create_backup()
upload_to_s3()
