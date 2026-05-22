import json

def split(path, stage1_ratio, stage1_path, stage2_path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    n = len(data)
    n1 = int(n * stage1_ratio)
    data1 = data[:n1]
    data2 = data[n1:]
    with open(stage1_path, 'w', encoding="utf-8") as f:
        json.dump(data1, f, ensure_ascii=False)
    with open(stage2_path, "w", encoding="utf-8") as f:
        json.dump(data2, f, ensure_ascii=False)

if __name__ == '__main__':
    split('data/NaCGEC/train.json', 0.7, 'data/NaCGEC/train_stage1.json', 'data/NaCGEC/train_stage2.json')
