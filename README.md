# CyberLab Baseline

## System Overview

* Node: cyberlab-node1
* Client: cyberlab-client1
* Access: Chrome Remote Desktop

## Environment Setup

* Windows 11
* VS Code installed
* Git installed
* 7-Zip installed
* PowerToys configured (keyboard remap)
* Python installed
* Scapy installed
* Wireshark installed

## Structure

* C:\CyberLab\

  * Class
  * Projects
  * Tools
  * Downloads
  * Scratch

## Notes

* This repository tracks the baseline configuration of my CyberLab environment.

## Wireshark - Initial Exploration

* Installed Wireshark
* Captured live network traffic
* Observed DNS queries (domain resolution)
* Observed TLS encrypted traffic

## Key Insight - Wireshark

* Most modern web traffic is encrypted
* DNS queries still reveal destination domains

## Network Architecture - Initial Validation

* Confirmed presence of a home network and a separate CyberLab network
* Confirmed the lab node operates on a different subnet than home devices
* Confirmed remote administration path from client to lab node
* Confirmed mesh coverage improvements after extender upgrade

## Network Discovery - Initial Scapy Scan

* Built and executed a basic ARP discovery script using Scapy
* Verified the lab subnet contains only the gateway and the Windows lab node
* Confirmed the CyberLab environment is controlled and low-noise

## Key Insight - Network Validation

* A network diagram is only a hypothesis until validated with live data
* ARP inspection, IP configuration, and scanning confirmed actual segmentation

## Current State

* Home network and CyberLab are logically separated
* Windows lab node is reachable via remote access
* Python tooling is operational
* Initial network discovery capability is working
* CyberLab currently contains minimal devices (intentional baseline)

## Next Steps

* Add additional targets to the CyberLab network
* Validate cross-network communication and isolation behavior
* Expand from host discovery to service discovery
* Begin controlled attack surface mapping
