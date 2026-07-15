# BI Trade Analytics Data Warehouse

BI Trade Analytics Data Warehouse — đồ án Master's BI, kiến trúc Hybrid Inmon–Kimball cho phân tích thương mại từ các nguồn UN Comtrade, GSO và TradeMap.

## Kiến trúc tổng quan

```text
VPS1 (Sources: FastAPI Mock + raw_data + postgres trademap)
  → VPS2 (ETL Engine: 01_extract → 02_transform → 03_load → 04_mining)
  → VPS3 (PostgreSQL: stg → ods → nds → dds → cube views)
```

## Warehouse layers

| Layer      | Schema | Design                                         | Role                                                      |
| ---------- | ------ | ---------------------------------------------- | --------------------------------------------------------- |
| Stage      | stage  | VARCHAR-heavy, lineage-friendly, raw ingestion | Capture source data with batch and extraction metadata    |
| ODS        | ods    | Typed and keyed, business rules applied        | Provide curated operational warehouse tables              |
| NDS        | nds    | 3NF with foreign keys                          | Normalize business entities and relationships             |
| DDS        | dds    | Star schema with surrogate keys                | Support analytical consumption and BI reporting           |
| Cube views | cube   | SQL views for semantic access                  | Expose analytics-friendly datasets for Power BI and Saiku |

## Production VPS mapping

| Service                     | IP           | Folder                 |
| --------------------------- | ------------ | ---------------------- |
| VPS1 - Mock sources         | 192.168.1.11 | vps1_data_sources/     |
| VPS2 - ETL engine           | 192.168.1.12 | vps2_data_integration/ |
| VPS3 - PostgreSQL warehouse | 192.168.1.13 | vps3_data_warehouse/   |

## Quick Start local

```bash
cp .env.example .env
docker compose up --build -d
```

### Kiểm tra hệ thống

```bash
docker compose ps
\dn
curl http://localhost:8000/health
curl http://localhost:8000/docs
```

### Chạy pipeline ETL thủ công

```bash
docker compose run --rm etl_engine python run_pipeline.py
```

### Chế độ phát triển tương tác

```bash
sleep infinity
docker exec -it <container_name> bash
```

## Cấu trúc thư mục

- vps1_data_sources/: FastAPI mock API, raw data và nguồn dữ liệu
- vps2_data_integration/: ETL engine (extract → transform → load → mining)
- vps3_data_warehouse/: PostgreSQL DDL, migrations và views cube
- saiku/: Saiku OLAP viewer và dashboard seed
- .github/workflows/: CI/CD deploy từng VPS
- .github/instructions/ và .github/skills/: Copilot customization
