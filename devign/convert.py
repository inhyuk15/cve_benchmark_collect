from datasets import load_from_disk

# 1. Arrow로 저장된 HF 데이터셋 불러오기
ds = load_from_disk("./devign_dataset")

# 2. JSONL로 변환
ds["train"].to_json("train.jsonl")
ds["validation"].to_json("validation.jsonl")
ds["test"].to_json("test.jsonl")

print("변환 완료! train.jsonl / validation.jsonl / test.jsonl 생성됨.")
