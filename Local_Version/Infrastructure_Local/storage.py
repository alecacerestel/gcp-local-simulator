import os
from datetime import datetime
from network import load_state, save_state

def create_bucket(bucket_name, location):
    """Simulates creating a Cloud Storage bucket"""
    state = load_state()
    
    # Create local directory that simulates the bucket
    bucket_path = os.path.join("../data/buckets", bucket_name)
    os.makedirs(bucket_path, exist_ok=True)
    
    bucket = {
        "name": bucket_name,
        "location": location,
        "path": bucket_path,
        "created_at": datetime.now().isoformat(),
        "objects": []
    }
    
    state["buckets"].append(bucket)
    save_state(state)
    
    print(f"[OK] Bucket created: {bucket_name}")
    print(f"   Location: {location}")
    print(f"   Local path: {bucket_path}")
    return bucket

def upload_to_bucket(bucket_name, file_path):
    """Simulates uploading a file to a bucket"""
    state = load_state()
    
    bucket = next((b for b in state["buckets"] if b["name"] == bucket_name), None)
    
    if not bucket:
        print(f"[ERROR] Bucket not found: {bucket_name}")
        return False
    
    if not os.path.exists(file_path):
        print(f"[ERROR] File not found: {file_path}")
        return False
    
    # Copy file to bucket directory
    import shutil
    filename = os.path.basename(file_path)
    dest_path = os.path.join(bucket["path"], filename)
    shutil.copy2(file_path, dest_path)
    
    bucket["objects"].append({
        "name": filename,
        "uploaded_at": datetime.now().isoformat()
    })
    save_state(state)
    
    print(f"[OK] File uploaded to bucket {bucket_name}: {filename}")
    return True

def list_buckets():
    """Lists all created buckets"""
    state = load_state()
    
    if not state["buckets"]:
        print("No buckets created")
        return
    
    print("\nStorage Buckets:")
    for bucket in state["buckets"]:
        print(f"   - {bucket['name']} ({bucket['location']})")
        if bucket.get("objects"):
            print(f"     Objects: {len(bucket['objects'])}")
