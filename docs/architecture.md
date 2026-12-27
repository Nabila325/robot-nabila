# Arsitektur Proyek

Proyek menggunakan pendekatan monorepo. Folder hardware menyimpan artefak perangkat
keras; firmware mewakili low-level control; robot_control menjadi contoh pengendali;
folder navigation dan perception disediakan untuk pengembangan mid/high-level.
Pipeline CI menguji program PID secara otomatis.
