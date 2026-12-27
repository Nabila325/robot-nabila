# Release v0.1.0

Rilis awal praktikum Version Control System dan CI/CD untuk Robotika.

## Fitur
- Implementasi PID untuk simulasi pengendalian kecepatan motor DC.
- Pembatasan keluaran PID sesuai batas aktuator.
- Anti-windup menggunakan conditional integration.
- Simulasi respons motor sederhana.
- Unit test otomatis menggunakan pytest.
- Workflow GitHub Actions untuk menjalankan unit test pada push dan pull request.

## Batasan
- Simulasi menggunakan model motor orde satu sederhana.
- Belum terhubung dengan sensor, driver motor, atau perangkat keras nyata.
