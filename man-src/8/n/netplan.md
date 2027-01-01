---
title: "netplan(8)"
name: "netplan"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan/"
description: "netplan – Netplan runtime CLI"
---

<p><b>netplan</b> - Netplan runtime CLI</p> <h2>SYNOPSIS</h2>
<pre><code>netplan [--debug ] [generate|apply|try|get|set|status]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page provides an overview of the Netplan runtime CLI commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>netplan generate</b> converts Netplan YAML into configuration files understood by the back ends ( <b><a href="/docs/linux/man/8-systemd-networkd/">systemd-networkd</a></b>(8) or <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8) ). It does not apply the generated configuration.</p>
<p><b>netplan apply</b> applies the current Netplan configuration to a running system.</p>
<p><b>netplan try</b> [ --timeout 120 ] takes a <b><a href="/docs/linux/man/5-netplan/">netplan</a></b>(5) configuration, applies it, and automatically rolls it back if the user does not confirm the configuration within a time limit.</p>
<p><b>netplan get</b> [ network.ethernets.eth0 ] reads YAML files from /{etc,lib,run}/netplan/*.yaml and returns a merged view of the current configuration.</p>
<p><b>netplan set</b> [ network.ethernets.eth0={dhcp4: true, dhcp6: true} ] writes a given key/value pair or JSON struct into a YAML file in /etc/netplan/ and validates its format.</p>
<p><b>netplan status</b> [ <i>interface</i> ] queries the current network configuration and displays it in human-readable format.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/netplan/</b></dt> 
<dd>Directory with YAML configuration files, describing the network configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-netplan/">netplan</a></b>(5), <b><a href="/docs/linux/man/8-netplan-generate/">netplan-generate</a></b>(8), <b><a href="/docs/linux/man/8-netplan-apply/">netplan-apply</a></b>(8), <b><a href="/docs/linux/man/8-netplan-try/">netplan-try</a></b>(8), <b>netplan-get</b>(8), <b>netplan-set</b>(8), <b>netplan-status</b>(8).</p> <h2>AUTHOR</h2>
<p>Lukas Märdian (slyon@ubuntu.com).</p>
