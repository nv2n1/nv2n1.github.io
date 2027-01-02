---
title: "ao-flash-lpc(1)"
name: "ao-flash-lpc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-flash-lpc/"
description: "ao-flash-lpc – flash a program to an LPC11U14-based AltOS device using openocd"
---

<p>ao-flash-lpc – flash a program to an LPC11U14-based AltOS device using openocd</p> <h2>SYNOPSIS</h2>
<pre><code>ao-flash-lpc file.elf</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-flash-lpc</i> loads the specified .elf file into the target device flash memory.</p> <h2>USAGE</h2>
<p><i>ao-flash-lpc</i> is a simple script that passes the correct arguments to openocd to load a file into the target device via a connected STlink debugging dongle.</p> <h2>SEE ALSO</h2>
<p>openocd(1)</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
