---
title: "wpa_passphrase(8)"
name: "wpa_passphrase"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wpa_passphrase/"
description: "wpa_passphrase – Generate a WPA PSK from an ASCII passphrase for a SSID"
---

<p>wpa_passphrase – Generate a WPA PSK from an ASCII passphrase for a SSID</p> <h2>SYNOPSIS</h2>
<pre><code>wpa_passphrase [ ssid ] [
    passphrase ]</code></pre><h2>OVERVIEW</h2>
<p><b>wpa_passphrase</b> pre-computes PSK entries for network configuration blocks of a <i>wpa_supplicant.conf</i> file. An ASCII passphrase and SSID are used to generate a 256-bit PSK.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>ssid</b></dt> 
<dd>The SSID whose passphrase should be derived.</dd> 
<dt><b>passphrase</b></dt> 
<dd>The passphrase to use. If not included on the command line, passphrase will be read from standard input.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-wpa_supplicant-conf/">wpa_supplicant.conf</a></b>(5) <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>LEGAL</h2>
<p>wpa_supplicant is copyright (c) 2003-2022, Jouni Malinen &lt;j@w1.fi&gt; and contributors. All Rights Reserved.</p>
<p>This program is licensed under the BSD license (the one with advertisement clause removed).</p>
