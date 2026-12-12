# Kyxgo PocketDeck 7

A portable terminal and deck build powered by a Raspberry Pi 5, a 7-inch display, custom physical controls, a 3D-printed enclosure, and a Python GPIO controller script.

## Overview

The goal of **Kyxgo PocketDeck 7** is to put a compact Linux/terminal setup and hardware controls into a single portable unit that is practical to build, test, and maintain.

## Hardware & Wiring

- **Compute:** Raspberry Pi 5 (40-pin GPIO header)
- **Display:** 7-inch display module
- **Controls & Indicators:**
  - `BTN1` on `GPIO17` (Physical Pin 11, active-low with internal pull-up to `GND`)
  - `BTN2` on `GPIO27` (Physical Pin 13, active-low with internal pull-up to `GND`)
  - `LED1` on `GPIO24` (Physical Pin 18, with current-limiting resistor)
  - `LED2` on `GPIO25` (Physical Pin 22, with current-limiting resistor)

Wiring layout reference: `wiring/pocketdeck-wiring.png`  
Original board layout: `wiring/original-board-layout.png`

## Enclosure (3D Design)

The enclosure is designed to house the Raspberry Pi 5, the 7-inch display, and the button/LED controls with accessible ports and mounting clearance. CAD / printable files will be added under `manufacturing/` as they are finalized.

## Firmware

The hardware control script is in `pocketdeck_hat.py`. It listens for button presses on `GPIO17` and `GPIO27`, toggles or blinks the status LEDs on `GPIO24` and `GPIO25`, and cleans up GPIO pins on exit.


## Enclosure & Fabrication Notes

- **Base CAD File:** `manufacturing/pocketdeck-enclosure.stl` (base outer enclosure box).
- **Manual Cutouts & Build Plan:** Right now, this `.stl` is a clean base enclosure so I can wrap up the design review and focus on my exams. Once my exams are over and I start physically building the project, I will make the cutouts for the 7-inch display, buttons, LEDs, ports, and ventilation manually during assembly.
- **Orange Light / LED Note:** The third orange light is purely a showpiece/visual indicator wired directly for power/look—it has no functional or code role in the project.
- 
### Running the Script

```bash
pip install gpiozero
python3 pocketdeck_hat.py


