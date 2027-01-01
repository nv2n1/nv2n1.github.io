---
title: "netplan-get(8)"
name: "netplan-get"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-get/"
description: "netplan-get – read merged Netplan YAML configuration"
---

<p>netplan-get – read merged Netplan YAML configuration</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] get -h|--help</p><p>netplan [--debug] get [--root-dir=ROOT_DIR] [key]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan get key</b><b></b> reads all YAML files from /{etc,lib,run}/netplan/*.yaml and returns a merged view of the current configuration.</p>
<p>You can specify all as a key (the default) to get the full YAML tree or extract a subtree by specifying a nested key like: [network.]ethernets.eth0.</p>
<p>For details of the configuration file format, see <b></b><b>netplan</b><b></b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>--root-dir</dt> 
<dd>Read YAML files from this root instead of /.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-set</b><b></b>(8), <b></b><b>netplan-dbus</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Lukas Märdian (lukas.maerdian@canonical.com).</p>
