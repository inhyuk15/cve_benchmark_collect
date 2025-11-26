from datasets import load_dataset
data = load_dataset("DetectVul/devign")

data.save_to_disk("./devign_dataset")
