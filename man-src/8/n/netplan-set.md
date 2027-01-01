---
title: "netplan-set(8)"
name: "netplan-set"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-set/"
description: "netplan-set – write Netplan YAML configuration snippets to file"
---

<p>netplan-set – write Netplan YAML configuration snippets to file</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] set -h|--help</p><p>netplan [--debug] set [--root-dir=ROOT_DIR] [--origin-hint=ORIGIN_HINT] [key=value]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan set [key=value]</b><b></b> writes a given key/value pair or YAML subtree into a YAML file in /etc/netplan/ and validates its format.</p>
<p>You can specify a single value as: &quot;[network.]ethernets.eth0.addresses=[1.2.3.4/24, 5.6.7.8/24]&quot; or a full subtree as: &quot;[network.]ethernets.eth0={dhcp4: true, dhcp6: true}&quot;.</p>
<p>For details of the configuration file format, see <b></b><b>netplan</b><b></b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>--root-dir</dt> 
<dd>Write YAML files into this root instead of /.</dd> 
<dt>--origin-hint</dt> 
<dd>Specify a name for the configuration file, e.g.: 70-netplan-set =&gt; /etc/netplan/70-netplan-set.yaml.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-get</b><b></b>(8), <b></b><b>netplan-dbus</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Lukas Märdian (lukas.maerdian@canonical.com).</p>
