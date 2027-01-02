---
title: "st-info(1)"
name: "st-info"
section: "1"
letter: "s"
url: "/docs/linux/man/1-st-info/"
description: "st-info – Provides information about connected STLink and STM32 devices"
---

<p>st-info – Provides information about connected STLink and STM32 devices</p> <h2>SYNOPSIS</h2>
<pre><code>st-info [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Provides information about connected STLink programmers and STM32 devices: Serial code, openocd, flash, sram, page size, chipid, description.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>–version</b></dt> 
<dd>Print version information</dd> 
<dt><b>--flash</b></dt> 
<dd>Display amount of flash memory available in the device</dd> 
<dt><b>--sram</b></dt> 
<dd>Display amount of sram memory available in device</dd> 
<dt><b>--descr</b></dt> 
<dd>Display textual description of the device</dd> 
<dt><b>--pagesize</b></dt> 
<dd>Display the page size of the device</dd> 
<dt><b>--chipid</b></dt> 
<dd>Display the chip ID of the device</dd> 
<dt><b>--serial</b></dt> 
<dd>Display the serial code of the device</dd> 
<dt><b>--probe</b></dt> 
<dd>Display the summarized information of the connected programmers and devices</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display information about connected programmers and devices</p>
<dl> 
 
<dd> <pre>$ st-info --probe
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>st-util(1), st-flash(1)</p> <h2>COPYRIGHT</h2>
<p>This work is copyrighted. Stlink contributors. See <i>LICENSE</i> file in the stlink source distribution.</p>
