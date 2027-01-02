---
title: "st-flash(1)"
name: "st-flash"
section: "1"
letter: "s"
url: "/docs/linux/man/1-st-flash/"
description: "st-flash – Flash binary files to STM32 device"
---

<p>st-flash – Flash binary files to STM32 device</p> <h2>SYNOPSIS</h2>
<pre><code>st-flash [OPTIONS] {read|write|erase} [FILE] &lt;ADDR&gt; &lt;SIZE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Flash binary files to arbitrary sections of memory, or read arbitrary addresses of memory out to a binary file.</p>
<p>You can use this instead of st-util(1) if you prefer, but remember to use the <b>.bin</b> image, rather than the <b>.elf</b> file.</p>
<p>Use hexadecimal format for the <i>ADDR</i> and <i>SIZE</i>.</p> <h2>COMMANDS</h2>
<dl> 
<dt>write <i>FILE</i> <i>ADDR</i></dt> 
<dd>Write firmware <i>FILE</i> to device starting from <i>ADDR</i></dd> 
<dt>read <i>FILE</i> <i>ADDR</i> <i>SIZE</i></dt> 
<dd>Read firmware from device starting from <i>ADDR</i> up to <i>SIZE</i> bytes to <i>FILE</i></dd> 
<dt>erase</dt> 
<dd>Perform a mass erasing of the device firmware</dd> 
<dt>reset</dt> 
<dd>Reset the target</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version information</dd> 
<dt>--debug</dt> 
<dd>TODO</dd> 
<dt>--reset</dt> 
<dd>Trigger a reset both before and after flashing</dd> 
<dt>--opt</dt> 
<dd>Enable ignore ending empty bytes optimization</dd> 
<dt>--serial <i>iSerial</i></dt> 
<dd>TODO</dd> 
<dt>--flash=fsize</dt> 
<dd>Where fsize is the size in decimal, octal, or hex followed by an optional multiplier `k' for KB, or `m' for MB. Use a leading “0x” to specify hexadecimal, or a leading zero for octal.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Flash firmware.bin to device</p>
<dl> 
 
<dd> <pre>$ st-flash write firmware.bin 0x8000000
    </pre> </dd>
</dl>
<p>Read firmware from device (4096 bytes)</p>
<dl> 
 
<dd> <pre>$ st-flash read firmware.bin 0x8000000 0x1000
    </pre> </dd>
</dl>
<p>Erase firmware from device</p>
<dl> 
 
<dd> <pre>$ st-flash erase
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>st-util(1), st-info(1)</p> <h2>COPYRIGHT</h2>
<p>This work is copyrighted. Stlink contributors. See <i>LICENSE</i> file in the stlink source distribution.</p>
