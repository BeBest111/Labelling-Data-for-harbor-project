# Auto-labeling with Autodistill - Ship Detection (Phát hiện tàu thuyền)

Mục tiêu: dùng Autodistill để tự động "grounding" và label các ảnh tàu thuyền trong thư mục `images/`.

## 🚢 Các loại tàu được nhận diện

0. **cargo carrier** (tàu chở hàng)
1. **container ship** (tàu container)
2. **fishing boat** (tàu đánh cá)
3. **ore carrier** (tàu chở quặng)
4. **passenger ship** (tàu chở khách)

## 📁 Tệp trong project

- `requirements.txt` — các package cần cài (autodistill + plugins)
- `label_images.py` — wrapper chạy CLI `autodistill` với tham số tiện dụng
- `ship_ontology.json` — mapping prompt → class labels cho 5 loại tàu
- `train_ship_detector.py` — script train YOLOv8 model
- `predict_ships.py` — script chạy inference với model đã train
- `quickstart.sh` — script tự động setup và chạy (Linux/Mac)
- `README.md` — hướng dẫn này

## 🚀 Hướng dẫn nhanh (Linux / bash)

### Cách 1: Dùng script tự động (khuyến nghị)

```bash
# Chạy 1 lệnh duy nhất để setup và label
./quickstart.sh
```

### Cách 2: Chạy từng bước

#### 1) Tạo môi trường và cài đặt:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

#### 2) Thêm ảnh tàu vào thư mục `images/`

Đặt các file ảnh (.jpg, .png, etc.) chứa tàu thuyền vào thư mục `images/`.

#### 3) Chạy auto-label:

```bash
python label_images.py
```

Hoặc với các tham số tùy chỉnh:

```bash
python label_images.py --input ./images --output ./dataset \
  --base grounding_dino --target yolov8
```

Script sẽ tự động load ontology từ `ship_ontology.json` và tạo dataset trong `./dataset`.

#### 4) Train model YOLOv8:

```bash
python train_ship_detector.py --epochs 100 --imgsz 640
```

Hoặc với model lớn hơn:

```bash
python train_ship_detector.py --model yolov8m.pt --epochs 200 --imgsz 1280
```

#### 5) Chạy inference:

```bash
# Inference trên 1 ảnh
python predict_ships.py --source path/to/ship.jpg --save --show

# Inference trên cả folder
python predict_ships.py --source ./images --save --conf 0.5
```

## 📋 Giải thích các tham số

- `--input` : thư mục chứa ảnh chưa label (mặc định `./images`)
- `--output` : thư mục sẽ chứa dataset được tạo (mặc định `./dataset`)
- `--base` : base model plugin - mô hình nền tảng lớn để detect objects
  - `grounding_dino` (nhanh, cần ít RAM hơn) ✅ khuyến nghị
  - `grounded_sam` (chính xác hơn, cần nhiều RAM/VRAM)
- `--target` : target model plugin - mô hình nhỏ sẽ được train
  - `yolov8` ✅ khuyến nghị (nhanh, chính xác)
- `--ontology-file` : đường dẫn tới file JSON ontology (mặc định `./ship_ontology.json`)

## 🎯 Cấu trúc Ontology (ship_ontology.json)

```json
{
  "cargo carrier": "cargo_carrier",
  "container ship": "container_ship",
  "fishing boat": "fishing_boat",
  "ore carrier": "ore_carrier",
  "passenger ship": "passenger_ship"
}
```

Mỗi entry có dạng `"prompt": "class_label"`:
- **prompt** (key): text gửi tới base model để tìm object
- **class_label** (value): tên class sẽ lưu trong dataset

## 📦 Kết quả output

Sau khi chạy xong, thư mục `./dataset` sẽ có cấu trúc:

```
dataset/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── data.yaml
```

File `data.yaml` chứa config để train YOLOv8.

## 🔧 Ghi chú và troubleshooting

### Lỗi PyTorch model weights
Nếu thấy lỗi `PytorchStreamReader failed reading zip archive`, xóa cache:
```bash
rm -rf ~/.cache/autodistill/
```

### GPU vs CPU
- **GPU** (CUDA): nhanh hơn nhiều, cần NVIDIA GPU với CUDA toolkit
- **CPU**: chậm hơn nhưng vẫn chạy được, khuyến nghị dùng ảnh ít (< 50 ảnh) để test

### Cài thêm base models
Nếu muốn thử base model khác:
```bash
pip install autodistill-grounded-sam  # Grounded SAM
pip install autodistill-owl-vit        # OWL-ViT
```

### Train model sau khi label xong

Sau khi có dataset, train YOLOv8:
```bash
yolo task=detect mode=train model=yolov8n.pt data=./dataset/data.yaml epochs=100 imgsz=640
```

Hoặc dùng Python:
```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
results = model.train(data='./dataset/data.yaml', epochs=100, imgsz=640)
```

## 🚀 Chạy inference với model đã train

```python
from ultralytics import YOLO

model = YOLO('./runs/detect/train/weights/best.pt')
results = model.predict('path/to/ship-image.jpg', conf=0.5)
results[0].show()  # hiển thị kết quả
```

## 📚 Tài liệu tham khảo

- [Autodistill Docs](https://docs.autodistill.com)
- [Autodistill GitHub](https://github.com/autodistill/autodistill)
- [YOLOv8 Docs](https://docs.ultralytics.com)
- [Available Base Models](https://github.com/autodistill/autodistill#-available-models)
