---
title: "netplan-ip(8)"
name: "netplan-ip"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-ip/"
description: "netplan-ip – retrieve IP information (like DHCP leases) from the system"
---

<p>netplan-ip – retrieve IP information (like DHCP leases) from the system</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] ip -h|--help</p><p>netplan [--debug] ip COMMAND [--root-dir=ROOT_DIR] ARGUMENTS</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan ip</b><b></b> retrieves IP information (like DHCP leases) from the system.</p> <h2>DHCP COMMANDS</h2>
<dl> 
<dt><b></b><b>leases</b><b></b> INTERFACE</dt> 
<dd>Displays DHCP IP leases</dd>
</dl>
<p>Example: netplan ip leases enp5s0</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>--root-dir</dt> 
<dd>Read YAML files from this root instead of /.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-get</b><b></b>(8), <b></b><b>netplan-status</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Danilo Egea Gondolfo (danilo.egea.gondolfo@canonical.com).</p>
