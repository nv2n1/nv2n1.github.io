---
title: "cowpatty(1)"
name: "cowpatty"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cowpatty/"
description: "cowpatty – Brute-force dictionary attack against WPA-PSK"
---

<p>cowpatty – Brute-force dictionary attack against WPA-PSK</p> <h2>DESCRIPTION</h2>
<p>Implementation of an offline dictionary attack against WPA/WPA2 networks using PSK-based authentication (e.g. WPA-Personal)</p> <h2>SYNOPSIS</h2>
<pre><code>cowpatty &lt; -d | -r &gt; &lt; HASH-FILE | CAPTURE-FILE &gt; -f WORDLIST -s SSID</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Dictionary file</dd> 
<dt><b>-d</b></dt> 
<dd>Hash file (genpmk)</dd> 
<dt><b>-r</b></dt> 
<dd>Packet capture file</dd> 
<dt><b>-s</b></dt> 
<dd>Network SSID (enclose in quotes if SSID includes spaces)</dd> 
<dt><b>-c</b></dt> 
<dd>Check for valid 4-way frames, does not crack</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help information and exit</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose information (more <b>-v</b> for more verbosity)</dd> 
<dt><b>-V</b></dt> 
<dd>Print program version and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>cowpatty was developed Joshua Wright &lt;jwright@hwillhackforsushi.com&gt;.</p>
<p>This manual page was written by Samuel Henrique &lt;samueloph@debian.org&gt; for the Debian project, it was based on <b>cowpatty -h</b> output and can be used by other projects as well.</p> <h2>SEE ALSO</h2>
<p><b>genpmk(1)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airodump-ng/">airodump-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airmon-ng/">airmon-ng</a>(1)</b> <br/> <b>wifite(1)</b></p>
