import json
import csv
from pathlib import Path

def json_to_csv(input_json_path, output_csv_path):
    # 读取JSON文件
    with open(input_json_path, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)
    
    # 检查数据是否是列表形式
    if not isinstance(data, list):
        data = [data]
    
    # 收集所有可能的字段名
    fieldnames = set()
    for item in data:
        fieldnames.update(item.keys())
    fieldnames = sorted(fieldnames)
    
    # 写入CSV文件
    with open(output_csv_path, 'w', encoding='utf-8', newline='') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        
        # 写入标题行
        writer.writeheader()
        
        # 写入数据行
        for item in data:
            # 对于每个字段，如果JSON中没有则设为空字符串
            row = {field: item.get(field, '') for field in fieldnames}
            writer.writerow(row)

if __name__ == '__main__':
    # 输入输出文件路径
    input_json = Path('input.json')  # 替换为你的输入JSON文件路径
    output_csv = Path('output.csv')  # 替换为你想要的输出CSV文件路径
    
    # 执行转换
    json_to_csv(input_json, output_csv)
    print(f"成功将 {input_json} 转换为 {output_csv}")