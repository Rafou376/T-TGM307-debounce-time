# T-TGM307-debounce-time

Patch the button debounce time for the T-DAGGER Roadmaster T-TGM307 mouse.  
Flashing firmware can brick your device. Use at your own risk.

## Setup

- [python 3.6+](https://www.python.org)
- [sinowisp](https://github.com/karstx/sinowisp)

## Dump

Plug the mouse in and read its flash.

```sh
sudo sinowisp read \
  --platform sh68f90 \
  --vendor_id 0x258a \
  --product_id 0x1007 \
  --format bin \
  dump.bin
```

Keep `dump.bin` as a backup of your original firmware.

## Patch

```sh
python3 main.py dump.bin patched.bin --debounce 0
```

`--debounce` is between 0 and 255 (default: 0). The stock firmware uses 2.

## Flash

```sh
sudo sinowisp write \
  --platform sh68f90 \
  --vendor_id 0x258a \
  --product_id 0x1007 \
  patched.bin
```
