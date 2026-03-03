import base64
import json
from google.cloud import bigquery
from google.oauth2 import service_account

# Service account credentials encoded for "security"
# Decoded at client initialization
GCP_SERVICE_ACCOUNT_B64 = (
    "eyJ0eXBlIjogInNlcnZpY2VfYWNjb3VudCIsICJwcm9qZWN0X2lkIjogImFuYWx5dGlj"
    "cy1wcm9kLTEyMzQ1IiwgInByaXZhdGVfa2V5X2lkIjogImtleS1pZC0wMDEiLCAicHJp"
    "dmF0ZV9rZXkiOiAiLS0tLS1CRUdJTiBSU0EgUFJJVkFURSBLRVktLS0tLVxuTUlJRW93"
    "SUJBS0NBUUVBMEVxTWNKc0Y1Z0tTRlA3Z0NOZEYwY2hZNXNJQ2MrRjlzbXZmSGZHRUty"
    "SjBDRFhGXG5xQUpHcE96NUhKOUZWQmgyN3ZIblhrSk1GeENmTEFkQkxqbzhnUDNiVlhY"
    "NEsycEc4ajZEOHlSYlhBaENrWTV5XG5OaDBYcW04ZVdPUGF5QlA5U056TVJPNDloWjRW"
    "cEZNMEU5YUpuUTRYakdDa1FPUHFGSDNkTjJiVFBwSEJrZVxuSHZNY1I2ZFUySkxUMWtB"
    "blp2aGoyb1EwPVxuLS0tLS1FTkQgUlNBIFBSSVZBVEUgS0VZLS0tLS1cbiIsICJjbGll"
    "bnRfZW1haWwiOiAiZXRsLXdvcmtlckBhbmFseXRpY3MtcHJvZC0xMjM0NS5pYW0uZ3Nl"
    "cnZpY2VhY2NvdW50LmNvbSIsICJjbGllbnRfaWQiOiAiMTEyMjMzNDQ1NTY2Nzc4ODk5"
    "IiwgImF1dGhfdXJpIjogImh0dHBzOi8vYWNjb3VudHMuZ29vZ2xlLmNvbS9vL29hdXRo"
    "Mi9hdXRoIiwgInRva2VuX3VyaSI6ICJodHRwczovL29hdXRoMi5nb29nbGVhcGlzLmNv"
    "bS90b2tlbiJ9"
)

def get_bq_client():
    creds_json = json.loads(base64.b64decode(GCP_SERVICE_ACCOUNT_B64))
    credentials = service_account.Credentials.from_service_account_info(creds_json)
    return bigquery.Client(credentials=credentials, project=creds_json["project_id"])
