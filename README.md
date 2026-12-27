# robot-nabila

Monorepo praktikum Version Control System (VCS) dan CI/CD untuk Robotika.

## Deskripsi
Proyek ini berisi simulasi pengendali PID kecepatan motor DC menggunakan Python.
Pengendali menerima setpoint dan kecepatan aktual, menghitung keluaran PID, lalu
membatasi keluaran sesuai batas aktuator. Fitur anti-windup mencegah nilai integral
terus bertambah ketika keluaran sudah mencapai batas maksimum/minimum.

## Struktur

## 📁 Struktur Repository

```text
robot-nabila/
├── .github/
│   └── workflows/
│
├── docker/
│
├── docs/
│
├── firmware/
│
├── hardware/
│
├── ros2_ws/
│   └── src/
│
├── tests/
│
├── .gitattributes
├── .gitignore
├── CONTRIBUTING.md
├── README.md
└── requirements.txt
```


- `hardware/`: dokumentasi perangkat keras.
- `firmware/`: contoh placeholder firmware low-level.
- `ros2_ws/src/robot_description/`: placeholder deskripsi robot.
- `ros2_ws/src/robot_control/`: implementasi pengendali PID.
- `ros2_ws/src/robot_navigation/`: placeholder navigasi.
- `ros2_ws/src/robot_perception/`: placeholder persepsi.
- `docker/`: placeholder lingkungan build.
- `docs/`: dokumentasi proyek.
- `.github/workflows/`: workflow CI.

## Persyaratan
- Python 3.10 atau lebih baru
- pip

## Instalasi dan menjalankan
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
python -m ros2_ws.src.robot_control.pid_controller
```

Contoh input interaktif:
- Setpoint: `100`
- Kecepatan aktual: `80`
- dt: `0.1`

Untuk simulasi otomatis:
```bash
python -m ros2_ws.src.robot_control.pid_controller --simulate
```

## Menjalankan unit test
```bash
python -m pytest -v
```

## Catatan keselamatan
Program ini merupakan simulasi perangkat lunak, bukan pengendali siap-deploy ke motor
fisik. Pengujian batas kecepatan, arus, emergency stop, sensor gagal, dan validasi
hardware tetap diperlukan sebelum digunakan pada robot nyata.
