#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Map Preview Generator for Mapbox
--------------------------------
地名または座標から Mapbox Static Map の URL を生成するスクリプト。

Example:
    export MAPBOX_ACCESS_TOKEN="pk.xxxxxx"
    python map_preview.py "Tokyo Tower" --zoom 13 --style dark-v10
"""

import os
import sys
import argparse
import requests


def search_location(location_name, debug=False):
    """Search a location using Mapbox Geocoding API."""
    MAPBOX_ACCESS_TOKEN = os.getenv("MAPBOX_ACCESS_TOKEN")
    if not MAPBOX_ACCESS_TOKEN:
        raise ValueError("Missing MAPBOX_ACCESS_TOKEN environment variable")

    url = f"https://api.mapbox.com/geocoding/v5/mapbox.places/{location_name}.json"
    params = {"access_token": MAPBOX_ACCESS_TOKEN, "limit": 1}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        print(f"[ERROR] {response.status_code}: {response.text}")
        return None, None

    data = response.json()
    if debug:
        print("[DEBUG] Geocoding API Response:")
        print(data)

    if "features" in data and data["features"]:
        place = data["features"][0]
        return place["place_name"], place["center"]
    else:
        return None, None


def generate_map_preview(latitude, longitude, style, zoom, bearing, pitch, width, height, debug=False):
    """Generate Mapbox Static Map URL."""
    MAPBOX_ACCESS_TOKEN = os.getenv("MAPBOX_ACCESS_TOKEN")
    if not MAPBOX_ACCESS_TOKEN:
        raise ValueError("Missing MAPBOX_ACCESS_TOKEN environment variable")

    # longitude,latitude order!
    url = (
        f"https://api.mapbox.com/styles/v1/mapbox/{style}/static/"
        f"{longitude},{latitude},{zoom},{bearing},{pitch}/{width}x{height}"
        f"?access_token={MAPBOX_ACCESS_TOKEN}"
    )

    if debug:
        print("[DEBUG] Generated URL:")
        print(url)

    return url


def main():
    parser = argparse.ArgumentParser(
        description="Generate a Mapbox static map preview URL from a location or coordinates."
    )

    parser.add_argument("location", help="Location name or description (e.g., 'Tokyo Tower')")
    parser.add_argument("--lat", type=float, help="Latitude (if known)")
    parser.add_argument("--lon", type=float, help="Longitude (if known)")

    # Map options
    parser.add_argument(
        "-s", "--style",
        choices=["light-v10", "dark-v10", "outdoors-v11", "satellite-streets-v11", "streets-v12"],
        default="light-v10",
        help="Map style (default: light-v10)"
    )
    parser.add_argument("--zoom", type=float, default=10.0, help="Zoom level (0–22, default: 10)")
    parser.add_argument("--bearing", type=float, default=0.0, help="Rotation angle in degrees (default: 0)")
    parser.add_argument("--pitch", type=float, default=0.0, help="Tilt angle (0–60, default: 0)")
    parser.add_argument("--width", type=int, default=800, help="Image width in pixels (max 1280)")
    parser.add_argument("--height", type=int, default=600, help="Image height in pixels (max 1280)")
    parser.add_argument("--debug", action="store_true", help="Show detailed debug output")

    args = parser.parse_args()

    # If lat/lon not provided, fetch from API
    if args.lat is None or args.lon is None:
        if args.debug:
            print(f"[INFO] Searching '{args.location}' via Mapbox Geocoding API...")
        name, coords = search_location(args.location, debug=args.debug)
        if name is None:
            print("[ERROR] Location not found.")
            sys.exit(1)
        longitude, latitude = coords
        print(f"[INFO] Found: {name} ({latitude:.4f}, {longitude:.4f})")
    else:
        latitude = args.lat
        longitude = args.lon
        print(f"[INFO] Using provided coordinates: ({latitude}, {longitude})")

    # Generate map preview URL
    url = generate_map_preview(
        latitude=latitude,
        longitude=longitude,
        style=args.style,
        zoom=args.zoom,
        bearing=args.bearing,
        pitch=args.pitch,
        width=args.width,
        height=args.height,
        debug=args.debug,
    )

    print("\nMap preview URL:")
    print(url)


if __name__ == "__main__":
    main()
