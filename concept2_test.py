import os

import logging
from dotenv import load_dotenv
import requests

logger = logging.getLogger()
logging.getLogger().setLevel(logging.DEBUG)
load_dotenv()

concept_key = os.getenv("CONCEPT2_TOKEN")

def connect_to_concept2(concept_key, base_url="https://log.concept2.com/api/users/me", uri=""):
    headers = {
        "Authorization": f"Bearer {concept_key}",
        "Accept": "application/vnd.c2logbook.v1+json",
    }
    try:
        response = requests.get(base_url + uri, headers=headers, timeout=15)
        print(f"/users/me{uri} : HTTP {response.status_code}")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 401:
            logger.error("Jeton invalide ou expiré")
        else:
            logger.error("Erreur HTTP %s", e.response.status_code)
    except requests.exceptions.Timeout:
        logger.error("Pas de réponse en 15 s")
    except requests.exceptions.RequestException as e:
        logger.error("Erreur réseau : %s", type(e).__name__)
    return None


response = connect_to_concept2(concept_key=concept_key)

response = connect_to_concept2(concept_key=concept_key, uri="/results")

