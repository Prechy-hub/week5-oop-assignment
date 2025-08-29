# file: test-oop.py
import pytest
from oop_assignment import Superhero, FlyingSuperhero, Car, Plane, Boat


# -------------------------------
# Tests for Assignment 1
# -------------------------------

def test_superhero_introduce():
    hero = Superhero("Spider-Man", "Web-shooting", "New York")
    assert "Spider-Man" in hero.introduce()
    assert "New York" in hero.introduce()


def test_superhero_use_power():
    hero = Superhero("Spider-Man", "Web-shooting", "New York")
    assert hero.use_power() == "Spider-Man uses Web-shooting!"


def test_flying_superhero_override():
    hero = FlyingSuperhero("Superman", "Super strength", "Metropolis", 500)
    assert "soars through the sky" in hero.use_power()
    assert "500" in hero.use_power()


# -------------------------------
# Tests for Activity 2
# -------------------------------

def test_car_move():
    car = Car()
    assert car.move() == "Driving 🚗"


def test_plane_move():
    plane = Plane()
    assert plane.move() == "Flying ✈️"


def test_boat_move():
    boat = Boat()
    assert boat.move() == "Sailing 🚤"
