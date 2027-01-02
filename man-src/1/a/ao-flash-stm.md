---
title: "ao-flash-stm(1)"
name: "ao-flash-stm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-flash-stm/"
description: "ao-flash-stm – flash a program to an STM32-based AltOS device using st-flash"
---

<p>ao-flash-stm – flash a program to an STM32-based AltOS device using st-flash</p> <h2>SYNOPSIS</h2>
<pre><code>ao-flash-stm file.elf</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-flash-stm</i> loads the specified .elf file into the target device flash memory.</p> <h2>USAGE</h2>
<p><i>ao-flash-stm</i> converts the specified .elf file into a raw binary file and then uses st-flash to load it into the target device via a connected STlink debugging dongle. If st-flash is not available, <i>ao-flash-stm</i> will emit an error message and terminate.</p> <h2>SEE ALSO</h2>
<p>st-flash(1)</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
