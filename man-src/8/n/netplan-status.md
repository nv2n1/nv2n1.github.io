---
title: "netplan-status(8)"
name: "netplan-status"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-status/"
description: "netplan-status – query networking state of the running system"
---

<p>netplan-status – query networking state of the running system</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] status -h|--help</p><p>netplan [--debug] status [interface]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan status [interface]</b><b></b> queries the current network configuration and displays it in human-readable format.</p>
<p>You can specify interface to display the status of a specific interface.</p>
<p>Currently, <b></b><b>netplan status</b><b></b> depends on systemd-networkd as a source of data and will try to start it if it's not masked.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>-a, --all</dt> 
<dd>Show all interface data including inactive.</dd> 
<dt>--diff</dt> 
<dd>Analyse and display differences between the current system configuration and network definitions present in the YAML files. The configuration analysed includes IP addresses, routes, MAC addresses, DNS addresses, search domains and missing network interfaces.</dd>
</dl>
<p>The output format is similar to popular diff tools, such diff and git diff. Configuration present only in the system (and therefore missing in the Netplan YAML) will be displayed with a + sign and will be highlighted in green. Configuration present only in Netplan (and therefore missing in the system) will be displayed with a - sign and highlighted in red. The same is applied to network interfaces.</p>
<dl> 
<dt>--diff-only</dt> 
<dd>Same as --diff but omits all the information that is not a difference.</dd> 
<dt>--root-dir</dt> 
<dd>Read YAML files from this root instead of /.</dd> 
<dt>--verbose</dt> 
<dd>Show extra information.</dd> 
<dt>-f <i></i><i>FORMAT</i><i></i>, --format <i></i><i>FORMAT</i><i></i></dt> 
<dd>Output in machine-readable json or yaml format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-get</b><b></b>(8), <b></b><b>netplan-ip</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Danilo Egea Gondolfo (danilo.egea.gondolfo@canonical.com).</p>
