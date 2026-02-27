import boto3
# importa o módulo de logging para registrar mensagens de logpython3 --version
import logging
# importa o módulo os para acessar variáveis de ambiente e manipular caminhos de arquivos
import os

def setup_logging():
    # Configura o logging para exibir mensagens de log no console
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def get_ec2_instances():
    ec2 = boto3.client('ec2')
    response = ec2.describe_instances()
    return response

def main():
    setup_logging()
    logging.info("Iniciando o script para obter instâncias EC2")

    try:
        instances = get_ec2_instances()
        logging.info("Script finalizado com sucesso")
    except Exception as e:
        logging.error(f"Erro ao obter instâncias EC2: {e}")
        return


if __name__ == "__main__":
    main()