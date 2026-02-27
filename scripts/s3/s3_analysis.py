import boto3
import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def list_buckets(s3_client):
    response = s3_client.list_buckets()
    return response.get('Buckets', [])

def has_lifecyle(s3_client, bucket_name):
    try: 
        s3_client.get_bucket_lifecycle_configuration(Bucket = bucket_name)
        return "Sim"
    except s3_client.exceptions.ClientError as e:
        if e.response['Error']['Code'] == 'NoSuchLifecycleConfiguration':
            return "Não"
        else:
            return "Erro"

def main():
    setup_logging()
    logging.info("Iniciando o script para listar buckets S3")

    s3 = boto3.client('s3')
    buckets = list_buckets(s3)

    for bucket in buckets:
        name = bucket['Name']
        created = bucket['CreationDate']
        lifecycle = has_lifecyle(s3, name)
        logging.info(f"Bucket Name: {name} | Criado em: {created} | Lifecycle: {lifecycle}")

    logging.info(f"total de buckets encontrados: {len(buckets)}")

if __name__ == "__main__":
    main()