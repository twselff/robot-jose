# robot-jose

Repositori praktikum pendahuluan Version Control dan DevOps untuk Robotika.

- Robot: **jose**
- Pemilik: twselff

## Struktur

```
robot-jose/
├── hardware/          # skematik KiCad, BOM, tautan CAD
├── firmware/          # low level: kendali PID (pid.py) + unit test
├── ros2_ws/src/       # mid & high level (description, control, navigation, perception)
├── docker/            # lingkungan build reproducible
├── docs/              # arsitektur, ADR, panduan
└── .github/workflows/ # pipeline CI
```

## Menjalankan unit test

```bash
pip install pytest
cd firmware && python -m pytest -v
```

## Konvensi commit

Memakai Conventional Commits: `tipe(lingkup): deskripsi`, contoh `feat(fw): tambah kendali PID dasar`.
