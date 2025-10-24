# 🗺️ Mapbox Static Map Generator

`mapbox.py` is a CLI tool** that uses the [Mapbox Static Images API](https://docs.mapbox.com/api/maps/static-images/) to
**a CLI tool** that generates static map image URLs from place names or coordinates.

It automatically searches for latitude and longitude when a place name is specified, and allows flexible adjustment of zoom, tilt, rotation, style, image size, etc.

--- ...

## 🚀 Main Features

- Automatic acquisition of latitude and longitude from addresses and place names
- Specify zoom, tilt, and rotation freely
- Select map style (light / dark / outdoors / satellite / streets)
- Change output image size (max 1280 x 1280)
- Display API response in debug mode

--- ....

## 🧩 Installation Instructions

### 1. clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

Replace `<your-username>` and `<your-repo-name>` as appropriate.

### Install dependent packages.

Install the dependent package(s): ```bash
pip install requests
install requests

or `requirements.txt`:

```bash
pip install -r requirements.txt
```

### Configure the Mapbox Access Token

Obtain an Access Token from your Mapbox account and set it to an environment variable.

macOS / Linux: ```bash
```bash
export MAPBOX_ACCESS_TOKEN="pk.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
````

Windows PowerShell: ```powershell
````powershell
setx MAPBOX_ACCESS_TOKEN "pk.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
````

---```powershell setx MAPBOX_ACCESS_TOKEN

## 🧭 Usage (Summary)

Basic command: ```bash
```bash
python mapbox.py "LOCATION".
```

Where `LOCATION` is a string of place names or addresses (e.g. `"Tokyo Tower"`).
If you want to use latitude and longitude directly, specify `--lat` and `--lon`.

--- `--lat` and `--lon` to use latitude and longitude directly.

## ⚙️ Command line arguments

```
usage: mapbox.py [-h] [--lat LAT] [--lon LON]
                 [--style {light-v10,dark-v10,outdoors-v11,satellite-streets-v11,streets-v12}]
                 [--zoom ZOOM] [--bearing BEARING] [--pitch PITCH]
                 [--width WIDTH] [--height HEIGHT] [--debug]
                 location
```

- `location` : name of place or address (e.g. `Tokyo Tower`) - **REQUIRED**.
- `--lat` / `--lon` : latitude / longitude (geocoding search is skipped if specified).
- `--style` : map style (`light-v10`, `dark-v10`, `outdoors-v11`, `satellite-streets-v11`, `streets-v12`) - default `light-v10`.
- `--zoom` : zoom level (0-22) - default `10`.
- `--bearing` : rotation angle (in degrees) - default `0`.
- `--pitch` : tilt angle (0-60) - default `0`.
- `--width` / `--height` : output image size (px, max 1280) - default `800x600`.
- `--debug` : enable debug output (display API responses, etc.)

--- `--width` / `--height

## 🧾 Execution example

### Automatic search by place name (default setting)
```bash
python mapbox.py "Tokyo Tower"
```

Example output: ```` ``` mapbox.py
```
[INFO] Found: Tokyo Tower, Minato City, Tokyo, Japan (35.6586, 139.7454)

Map preview URL:
https://api.mapbox.com/styles/v1/mapbox/light-v10/static/139.7454,35.6586,10,0,0/800x600?access_token=pk.xxxxx
````

### direct coordinates.
````bash
python mapbox.py "My Point" --lat 35.6895 --lon 139.6917 --zoom 12 --style dark-v10
```

### Specify style, tilt, and rotation.
```bash
python mapbox.py "Tokyo Station" --style satellite-streets-v11 --zoom 14 --pitch 30 --bearing 15
```

### change image size
````bash
python mapbox.py "Kyoto" --width 1024 --height 768
```

### Check API response in debug mode
````bash
python mapbox.py "Osaka" --debug
```

---``bash

## 🧱 Recommended repository configuration

````
mapbox-static-map/
├── mapbox.py
README.md
requirements.txt
requirements.txt


````
requests>=2.25.0
```

---`` requests>=2.25.0

## 📌 Implementation notes

- Mapbox's static image API uses `longitude,latitude` (longitude,latitude) as the coordinate order.
- Without a token, a 401 error will occur. Be sure to set the environment variable `MAPBOX_ACCESS_TOKEN`.
- The output is the **URL** of the static image. If you want to save the image directly to a file, consider the ability to add the `--save` option (to be added in the future).

------save` option (to be added in the future).

## License

MIT License
© 2025 Your Name

---Your Name

## 💡 Proposed Future Extension

- `--save <filename>` : automatically download and save the generated map image.
- `--marker` : option to put a pin at the specified coordinates.
- `--html` : output `<img>` tag for blog or note
- GUI front end (Streamlit, etc.)

---Streamlit, etc.)

Made with ❤️ using [Mapbox](https://www.mapbox.com/)

