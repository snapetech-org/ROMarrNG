SPK_NAME = romarr
SPK_VERS = 0.16.2
SPK_REV = 1
SPK_ICON = src/romarr.png

DEPENDS = cross/romarr

# A single SPK bundles CPython 3.12 wheels for both supported CPU families.
override ARCH=noarch

SPK_DEPENDS = "python312"

MAINTAINER = BlizzHacker
DESCRIPTION = ROMarr is the *arr for games. Request a title and ROMarr searches your indexers through Prowlarr, hands the best release to qBittorrent, SABnzbd or NZBGet, verifies what arrived against No-Intro and Redump, and files it into RomM, Gaseous, Retrom or a plain folder tree for ES-DE, Batocera, EmuDeck and RetroArch. ROMarr includes no games or BIOS files.
DISPLAY_NAME = ROMarr
CHANGELOG = "1. Update ROMarr to 0.16.2."

HOMEPAGE = https://github.com/snapetech-org/ROMarrNG
LICENSE  = MIT

STARTABLE = yes
SERVICE_USER = auto
SERVICE_SETUP = src/service-setup.sh

SERVICE_PORT = 6868
SERVICE_PORT_TITLE = $(DISPLAY_NAME) (HTTP)
ADMIN_PORT = $(SERVICE_PORT)

# The games shared folder: created if missing and made writable by sc-romarr.
WIZARDS_DIR = src/wizard
SERVICE_WIZARD_SHARENAME = wizard_games_share

# Large archives are extracted under TMPDIR; DSM's /tmp is a small tmpfs.
USE_ALTERNATE_TMPDIR = 1

POST_STRIP_TARGET = romarr_extra_install

include ../../mk/spksrc.spk.mk

# DSM chooses compatible wheels locally without contacting an index.
.PHONY: romarr_extra_install
romarr_extra_install:
	install -m 755 -d $(STAGING_DIR)/share/wheelhouse
	pip3 download --disable-pip-version-check --no-deps --only-binary=:all: \
	    --python-version 3.12 --implementation py --abi none --platform any \
	    --dest $(STAGING_DIR)/share/wheelhouse --requirement src/requirements-pure.txt
	set -e; for cpu in x86_64 aarch64; do \
	    pip3 download --disable-pip-version-check --no-deps --only-binary=:all: \
	        --python-version 3.12 --implementation cp --abi cp312 --platform manylinux2014_$$cpu \
	        --dest $(STAGING_DIR)/share/wheelhouse --requirement src/requirements-security.txt; \
	done
	cat src/requirements-pure.txt src/requirements-security.txt > $(STAGING_DIR)/share/wheelhouse/requirements.txt
