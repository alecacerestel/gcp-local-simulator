import json
import os
from datetime import datetime
from network import load_state, save_state

def create_gce_instance(name, zone, subnet_name, machine_type, image):
    """Simulates creating a Compute Engine instance (VM)"""
    state = load_state()
    
    instance = {
        "name": name,
        "zone": zone,
        "subnet": subnet_name,
        "machine_type": machine_type,
        "image": image,
        "status": "RUNNING",
        "created_at": datetime.now().isoformat(),
        "internal_ip": f"10.10.0.{len(state['instances']) + 2}"
    }
    
    state["instances"].append(instance)
    save_state(state)
    
    print(f"[OK] VM instance created: {name}")
    print(f"   Zone: {zone}")
    print(f"   Machine type: {machine_type}")
    print(f"   Subnetwork: {subnet_name}")
    print(f"   Internal IP: {instance['internal_ip']}")
    return instance

def restart_vm(vm_name):
    """Simulates restarting a VM"""
    state = load_state()
    
    for instance in state["instances"]:
        if instance["name"] == vm_name:
            instance["status"] = "RESTARTING"
            save_state(state)
            print(f"Restarting VM: {vm_name}")
            
            # Simulate it's running again
            instance["status"] = "RUNNING"
            save_state(state)
            print(f"[OK] VM restarted: {vm_name}")
            return True
    
    print(f"[ERROR] VM not found: {vm_name}")
    return False

def list_instances():
    """Lists all created instances"""
    state = load_state()
    
    if not state["instances"]:
        print("No instances created")
        return
    
    print("\nCompute Engine Instances:")
    for inst in state["instances"]:
        print(f"   - {inst['name']} ({inst['status']})")
        print(f"     Zone: {inst['zone']}, Type: {inst['machine_type']}, IP: {inst['internal_ip']}")

def create_disk(disk_name, zone, size_gb):
    """Simulates creating a disk"""
    state = load_state()
    
    disk = {
        "name": disk_name,
        "zone": zone,
        "size_gb": size_gb,
        "status": "READY",
        "created_at": datetime.now().isoformat()
    }
    
    state["disks"].append(disk)
    save_state(state)
    
    print(f"[OK] Disk created: {disk_name}")
    print(f"   Zone: {zone}")
    print(f"   Size: {size_gb} GB")
    return disk

def attach_disk(vm_name, disk_name):
    """Simulates attaching a disk to a VM"""
    state = load_state()
    
    vm_found = any(inst["name"] == vm_name for inst in state["instances"])
    disk_found = any(disk["name"] == disk_name for disk in state["disks"])
    
    if vm_found and disk_found:
        print(f"[OK] Disk {disk_name} attached to VM {vm_name}")
        return True
    else:
        print(f"[ERROR] VM or disk not found")
        return False
