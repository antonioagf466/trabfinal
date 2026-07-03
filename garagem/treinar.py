from ultralytics import YOLO


DATA_YAML = r"C:\Users\antonio-filho\Documents\senac\dataset_subset_robusto\data.yaml"


def main():
    modelo = YOLO("yolov8n.pt")

    modelo.train(
        data     = DATA_YAML,
        epochs   = 25,
        imgsz    = 512,
        batch    = 4,
        patience = 5,
        device   = "cpu",
        project  = "runs",
        name     = "placa_v3_robusto",
    )


if __name__ == "__main__":
    main()