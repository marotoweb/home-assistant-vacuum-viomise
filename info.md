# Viomi SE (V-RVCLM21A) vacuum integration for Home Assistant

[![hacs_badge](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/custom-components/hacs)

## Supported model

Viomi Robot Vacuum Cleaner SE, apparently the EU version, with firmware 4.0.9_0012 and tested on 4.0.9_0017.

The repository started as a fork of KrzysztofHajdamowicz/home-assistant-vacuum-styj02ym. The protocol work for the Viomi SE model was done for this project. Some parts of the code may not follow common Python conventions; the integration works, and improvements are welcome.

<img src="https://github.com/home-assistant/brands/raw/master/custom_integrations/viomise/logo.png" width=48%>

## Installation

This integration controls a Viomi SE vacuum cleaner (`viomi.vacuum.v19`) locally.

Before you install, get the IP address and the 32-character token of the vacuum.

On Home Assistant 2026.11 and later, install the integration from Settings > Marketplace. On earlier versions, use HACS.

You configure the integration in the Home Assistant UI after installation.

For full installation and configuration details, see the [main documentation on GitHub](https://github.com/marotoweb/home-assistant-vacuum-viomise).
