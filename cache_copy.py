import os
import shutil
from transformers import AutoModelForCausalLM, AutoTokenizer

def copy_distilgpt2(dest_folder="models/distilgpt2"):
    print("Downloading/loading model and tokenizer...")
    AutoModelForCausalLM.from_pretrained("distilgpt2")
    AutoTokenizer.from_pretrained("distilgpt2")

    cache_dir = os.path.expanduser("~/.cache/huggingface/hub")
    repo_folder = None
    for root, dirs, files in os.walk(cache_dir):
        if "distilgpt2" in root and "snapshots" in root:
            repo_folder = root
            break
    if not repo_folder:
        raise RuntimeError("Could not find distilgpt2 in Hugging Face cache")

    snapshot_dir = None
    for root, dirs, files in os.walk(repo_folder):
        if "pytorch_model.bin" in files:
            snapshot_dir = root
            break
    if not snapshot_dir:
        raise RuntimeError("Could not locate snapshot with model weights")

    os.makedirs(dest_folder, exist_ok=True)
    for file_name in os.listdir(snapshot_dir):
        src = os.path.join(snapshot_dir, file_name)
        dst = os.path.join(dest_folder, file_name)
        shutil.copy2(src, dst)
        print(f"Copied {file_name} -> {dst}")

    print(f"✅ Model files copied to {dest_folder}")

if __name__ == "__main__":
    copy_distilgpt2()
