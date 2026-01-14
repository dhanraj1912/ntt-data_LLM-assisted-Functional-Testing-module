import subprocess
from app.utils.logger import logger

def run_behave():
    logger.info("Starting BDD test execution")
    subprocess.run(["behave"], check=False)
    logger.info("BDD execution completed")
