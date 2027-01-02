---
title: "ao-flash-stm32f0x(1)"
name: "ao-flash-stm32f0x"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-flash-stm32f0x/"
description: "ao-flash-stm32f0x – flash a program to a STM32F0x-based AltOS device using openocd"
---

<p>ao-flash-stm32f0x – flash a program to a STM32F0x-based AltOS device using openocd</p> <h2>SYNOPSIS</h2>
<pre><code>ao-flash-stm32f0x file.elf</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-flash-stm32f0x</i> loads the specified .elf file into the target device flash memory.</p> <h2>USAGE</h2>
<p><i>ao-flash-stm32f0x</i> is a simple script that passes the correct arguments to openocd to load a file into the target device via a connected STlink debugging dongle.</p> <h2>SEE ALSO</h2>
<p>openocd(1)</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
