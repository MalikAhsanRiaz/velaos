# VelaOS convenience targets
.PHONY: help wallpapers check iso clean
help:
	@echo "make wallpapers  regenerate wallpaper + mockup images"
	@echo "make check       validate configs and scripts"
	@echo "make iso         build ISO via live-build (Debian 13, root, VM first)"
wallpapers:
	python3 scripts/make_assets.py
check:
	bash -n build/build-iso.sh
	python3 -c "import xml.etree.ElementTree as ET; ET.parse('config/labwc/rc.xml'); print('rc.xml OK')"
	python3 -c "import json,re; json.loads(re.sub(r'//.*','',open('config/waybar/config.jsonc').read())); print('waybar config OK')"
	python3 -c "import configparser; c=configparser.ConfigParser(interpolation=None); c.read(['config/fuzzel/fuzzel.ini','config/foot/foot.ini','config/gtk-3.0/settings.ini']); print('ini configs OK')"
	@test -x config/labwc/autostart || { echo "autostart not executable"; exit 1; }
	@for f in assets/wallpapers/*.png assets/screenshots/*.png; do test -s "$$f" || exit 1; done; echo "assets OK"
	@echo "all checks OK"
iso:
	sudo ./build/build-iso.sh
clean:
	rm -rf build/live
