import os
import sys
import pytest

# Memastikan folder utama terbaca oleh pytest saat dijalankan di GitHub Actions
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.kalkulator_suhu import konversi_suhu


def test_konversi_dari_celcius():
    hasil = konversi_suhu("1", 100)
    assert hasil["celcius"] == 100.0
    assert hasil["fahrenheit"] == 212.0
    assert hasil["kelvin"] == 373.15
    assert hasil["reamur"] == 80.0


def test_konversi_dari_fahrenheit():
    hasil = konversi_suhu("2", 32)
    assert hasil["celcius"] == 0.0
    assert hasil["fahrenheit"] == 32.0


def test_pilihan_tidak_valid():
    with pytest.raises(ValueError):
        konversi_suhu("9", 50)
