# BI Trade Analytics Data Warehouse

BI Trade Analytics Data Warehouse — đồ án Master's BI, kiến trúc Hybrid Inmon–Kimball cho phân tích thương mại, tích hợp dữ liệu từ UN Comtrade, GSO và TradeMap.

## Kiến trúc tổng quan

```text
VPS1 (Sources: FastAPI Mock + raw_data + postgres trademap)
  → VPS2 (ETL Engine: 01_extract → 02_transform → 03_load → 04_mining)
  → VPS3 (PostgreSQL: stg → ods → nds → dds → cube views)
```

## Warehouse layers

| Layer      | Schema | Design                                      | Role                                                        |
| ---------- | ------ | ------------------------------------------- | ----------------------------------------------------------- |
| Stage      | stage  | VARCHAR-heavy / raw ingestion               | Nhận dữ liệu nguồn thô, lưu giữ batch và metadata trích xuất |
| ODS        | ods    | Typed + keyed / business rules              | Chuẩn hóa dữ liệu, áp dụng quy tắc nghiệp vụ                 |
| NDS        | nds    | 3NF / foreign keys                          | Chuẩn hóa entity và quan hệ, chuẩn bị cho model dữ liệu tầng cao |
| DDS        | dds    | Star schema / surrogate keys                | Hỗ trợ phân tích, BI và báo cáo hiệu năng cao                |
| Cube views | cube   | SQL views for semantic access               | Expose analytic-friendly datasets for Power BI and Saiku    |

## Production VPS mapping

| Service                     | IP / Host placeholder | Folder                 |
| --------------------------- | --------------------- | ---------------------- |
| VPS1 - Mock sources         | vps1.example.local    | vps1_data_sources/     |
| VPS2 - ETL engine           | vps2.example.local    | vps2_data_integration/ |
| VPS3 - PostgreSQL warehouse | vps3.example.local    | vps3_data_warehouse/   |

> Replace host placeholders with the actual production addresses for your deployment.

## Quick Start local

1. Copy sample environment variables:

```bash
cp .env.example .env
```

2. Build and start the stack:

```bash
docker compose up --build -d
```

### Kiểm tra hệ thống

```bash
docker compose ps
```

Kiểm tra database schema:

```bash
docker compose exec postgres_dw psql -U postgres -d bi_dw -c '\dn'
```

Kiểm tra mock API:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/docs
```

### Chạy pipeline ETL thủ công

```bash
docker compose run --rm etl_engine python run_pipeline.py
```

### Chế độ phát triển tương tác

```bash
docker compose run --rm etl_engine sleep infinity
```

Sau khi container chạy, mở shell:

```bash
docker compose exec etl_engine bash
```

## Cấu trúc thư mục

- `vps1_data_sources/`: FastAPI mock source API, raw data files và TradeMap source database.
- `vps2_data_integration/`: Python ETL engine, gồm các module extract, transform, load, mining.
- `vps3_data_warehouse/`: PostgreSQL DDL, migrations, và warehouse schema cho stage, ods, nds, dds.
- `saiku/`: Saiku OLAP viewer seed, datasource và dashboard artifacts.
- `.github/workflows/`: CI/CD workflows để deploy từng VPS và chạy pipeline.
- `.github/instructions/`, `.github/skills/`: Copilot custom instructions và skill templates.
