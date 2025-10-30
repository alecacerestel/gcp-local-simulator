from network import *
from compute import *
from storage import *

print("=" * 70)
print("LOCAL GCP INFRASTRUCTURE SIMULATOR")
print("=" * 70)
print()

# Project configuration
project = "local-project"
region = "us-central1"

# VM configuration variables
debian_image = "debian-11"

vm_configs = [
    {
        'name': 'web-server-1',
        'zone': 'us-central1-a',
        'subnet_name': 'us-subnet',
        'machine_type': 'e2-medium',
        'vm_image': 'debian-11'
    },
    {
        'name': 'web-server-2',
        'zone': 'us-central1-b',
        'subnet_name': 'us-subnet',
        'machine_type': 'e2-small',
        'vm_image': 'ubuntu-20.04'
    }
]

bucket_config = [
    {'name': 'bkt-dev-001', 'location': 'us'},
    {'name': 'bkt-dev-002', 'location': 'eu'},
    {'name': 'bkt-prod-001', 'location': 'us'}
]

print("Step 1: Creating network infrastructure...")
print("-" * 70)
create_network(project, "app-vpc")
create_subnetwork(project, "app-vpc", "us-subnet", region, "10.10.0.0/28")
print()

print("Step 2: Creating Compute Engine instances...")
print("-" * 70)
create_gce_instance("test-1", "us-central1-a", "us-subnet", "e2-medium", debian_image)
print()

# Create multiple VMs
print("Step 3: Creating multiple VMs from configuration...")
print("-" * 70)
for config in vm_configs:
    create_gce_instance(
        config['name'],
        config['zone'],
        config['subnet_name'],
        config['machine_type'],
        config['vm_image']
    )
    print()

print("Step 4: Creating storage buckets...")
print("-" * 70)
create_bucket("bkt-dev-003", "us")
print()

for config in bucket_config:
    create_bucket(config['name'], config['location'])
    print()

print("Step 5: Creating and attaching disks...")
print("-" * 70)
create_disk("data-disk-1", "us-central1-a", 100)
attach_disk("test-1", "data-disk-1")
print()

print("=" * 70)
print("INFRASTRUCTURE CREATED SUCCESSFULLY")
print("=" * 70)
print()

# Show summary
print("INFRASTRUCTURE SUMMARY:")
print("=" * 70)
list_networks()
list_instances()
list_buckets()
print()

print("Tip: All data is saved in 'infrastructure_state.json'")
print("Tip: Buckets are created as folders in '../data/buckets/'")
