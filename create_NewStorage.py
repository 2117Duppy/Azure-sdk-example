from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient
from azure.mgmt.storage import StorageManagementClient
from azure.mgmt.storage.models import Sku, Kind
import os
import sys
import re

# ---------- CONFIG ----------
SUBSCRIPTION_ID = os.environ.get("AZURE_SUBSCRIPTION_ID")
if not SUBSCRIPTION_ID:
    print("Missing AZURE_SUBSCRIPTION_ID environment variable.")
    sys.exit(1)

LOCATION = os.environ.get("AZURE_LOCATION", "westus")
RESOURCE_GROUP = os.environ.get("AZURE_RESOURCE_GROUP", "rg-python-sdk")
STORAGE_ACCOUNT = os.environ.get("AZURE_STORAGE_ACCOUNT", "newstgaccntcdspcs")

# validate storage account name: 3-24 lowercase letters and numbers
if not re.fullmatch(r"[a-z0-9]{3,24}", STORAGE_ACCOUNT):
    print("Invalid STORAGE_ACCOUNT name. Use 3-24 lowercase letters and digits (no underscores).")
    sys.exit(1)

# ---------- AUTH ----------
credential = DefaultAzureCredential()

resource_client = ResourceManagementClient(credential, SUBSCRIPTION_ID)
storage_client = StorageManagementClient(credential, SUBSCRIPTION_ID)

# ---------- CREATE RESOURCE GROUP ----------
print("Creating Resource Group...")
resource_client.resource_groups.create_or_update(
    RESOURCE_GROUP,
    {"location": LOCATION}
)

# ---------- CREATE STORAGE ACCOUNT ----------
print("Creating Storage Account...")
poller = storage_client.storage_accounts.begin_create(
    RESOURCE_GROUP,
    STORAGE_ACCOUNT,
    {
        "location": LOCATION,
        "sku": Sku(name="Standard_LRS"),
        "kind": Kind.storage_v2
    }
)

poller.result()

print("✅ Done")
print(f"Resource Group: {RESOURCE_GROUP}")
print(f"Storage Account: {STORAGE_ACCOUNT}")
print("Blob Storage enabled by default (StorageV2)")