# Lightweight Embedded IoT Telemetry Ingestion Engine & Dashboard

A native, high-performance HTTP telemetry backend gateway designed to ingest, process, and persist data packets from remote hardware edge nodes (such as ESP32/ESP8266 microcontrollers). Built entirely using native standard libraries to maintain a minimal memory footprint suitable for embedded systems integration.

## 🚀 Key Architectural Features
- **Zero-Dependency Gateway**: Built using native Python routing layers without heavy third-party frameworks, optimized for resource-constrained server environments.
- **Relational Data Persistence**: Integrated an automated SQLite3 schema management system to securely log asynchronous node payloads.
- **Concurrent Node Simulation**: Developed a deterministic multi-threaded test harness simulating live telemetry packet bursts (Temperature metrics & Voltage stability readings).
- **Diagnostics Interface**: Structured a clean, responsive HTML5/CSS3 dashboard featuring automated meta-refresh data streams for real-time node operational visibility.

## 🛠️ System Architecture Stack
- **Firmware Interface Protocol**: HTTP GET/REST URL Parameter Architecture
- **Backend Runtime Environment**: Python Engine
- **Database Engine**: SQLite3 Relational Database Engine
- **Frontend Layer**: Native HTML5 / Modern CSS Grid & Flexbox

## 📊 Telemetry Packet Structure Data Model
Incoming hardware data packets are validated and mapped to the database schema using the following layout:
- `timestamp`: Automatic system clock logging (DATETIME)
- `device`: Unique hardware identifier string (TEXT)
- `temp`: Extracted thermal sensor feedback (REAL)
- `volt`: Evaluated battery rail voltage metric (REAL)
