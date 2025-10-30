import json
import os
from datetime import datetime

# File to simulate infrastructure state
INFRA_STATE_FILE = "infrastructure_state.json"

def load_state():
    """Loads the current infrastructure state"""
    if os.path.exists(INFRA_STATE_FILE):
        with open(INFRA_STATE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "networks": [],
        "subnets": [],
        "instances": [],
        "buckets": [],
        "disks": []
    }

def save_state(state):
    """Saves the infrastructure state"""
    with open(INFRA_STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, indent=2, fp=f)

def create_network(project, network_name):
    """Simulates creating a VPC network"""
    state = load_state()
    
    network = {
        "name": network_name,
        "project": project,
        "created_at": datetime.now().isoformat(),
        "status": "ACTIVE"
    }
    
    state["networks"].append(network)
    save_state(state)
    
    print(f"[OK] VPC network created: {network_name}")
    print(f"   Project: {project}")
    return network

def create_subnetwork(project, network_name, subnet_name, region, ip_range):
    """Simulates creating a subnetwork"""
    state = load_state()
    
    subnet = {
        "name": subnet_name,
        "network": network_name,
        "region": region,
        "ip_range": ip_range,
        "project": project,
        "created_at": datetime.now().isoformat()
    }
    
    state["subnets"].append(subnet)
    save_state(state)
    
    print(f"[OK] Subnetwork created: {subnet_name}")
    print(f"   Network: {network_name}")
    print(f"   Region: {region}")
    print(f"   IP range: {ip_range}")
    return subnet

def list_networks():
    """Lists all created networks"""
    state = load_state()
    
    if not state["networks"]:
        print("No networks created")
        return
    
    print("\nVPC Networks:")
    for net in state["networks"]:
        print(f"   - {net['name']} ({net['status']})")
    
    if state["subnets"]:
        print("\nSubnetworks:")
        for subnet in state["subnets"]:
            print(f"   - {subnet['name']} - Network: {subnet['network']} - IP: {subnet['ip_range']}")
