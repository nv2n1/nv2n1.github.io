---
title: "wifi-menu(1)"
name: "wifi-menu"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wifi-menu/"
description: "wifi-menu – Wireless settings dialog for netctl"
---

<p>wifi-menu – Wireless settings dialog for netctl</p>

 <h2>SYNOPSIS</h2>
<pre><code>wifi-menu [-h | --help] [-o | --obscure] [INTERFACE]</code></pre><h2>DESCRIPTION</h2>
<p><b>wifi-menu</b> interactively connect to a wireless network on <i>INTERFACE</i> using netctl. If only one wireless interface is available, <i>INTERFACE</i> can be omitted.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help  </dd> 
<dt><b>-o, --obscure</b></dt> 
<dd>Show asterisks for the characters of the password and store the password as a hexadecimal string   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>netctl</b>(1), <b>netctl-auto</b>(1), <b>netctl.profile</b>(5), <b>netctl.special</b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
