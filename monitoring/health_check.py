import requests
import logging
import time

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def check_health(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 'healthy':
                logging.info("Service is healthy")
                return True
            else:
                logging.warning("Service returned unhealthy status")
                return False
        else:
            logging.error(f"Health check failed with status {response.status_code}")
            return False
    except requests.RequestException as e:
        logging.error(f"Health check request failed: {e}")
        return False

if __name__ == "__main__":
    service_url = "http://localhost:3000/health"  # Adjust for your setup
    while True:
        check_health(service_url)
        time.sleep(60)  # Check every minute