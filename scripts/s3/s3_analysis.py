import boto3
import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def list_buckets():
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    return response.get('Buckets', [])

def main():
    setup_logging()
    logging.info("Iniciando o script para listar buckets S3")

    buckets = list_buckets()
    for bucket in buckets:
        logging.info(f"Bucket Name: {bucket['Name']}")

    logging.info(f"total de buckets encontrados: {len(buckets)}")

if __name__ == "__main__":
    main()