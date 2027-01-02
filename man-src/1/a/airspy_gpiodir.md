---
title: "airspy_gpiodir(1)"
name: "airspy_gpiodir"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airspy_gpiodir/"
description: "airspy_gpiodir – reconfigure GPIO Direction"
---

<p>airspy_gpiodir – reconfigure GPIO Direction</p> <h2>DESCRIPTION</h2>
<p>The Airspy is a tiny and efficient software defined radio receiver.</p>
<p>WARNING this tool reconfigures AirSpy GPIO Direction IN/OUT and can destroy GPIO/MCU in case of mistake</p> <h2>SYNOPSIS</h2>
<pre><code>airspy_gpiodir</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-p, --port_no &lt;p&gt;: set port number&lt;p&gt;[0,7] for subsequent read/write operations0</dt> 
 
<dt>-n, --pin_no &lt;n&gt;: set pin number&lt;n&gt;[0,31] for subsequent read/write operations0</dt> 
 
<dt>-r, --read: read port number/pin number direction specified by last -n argument, or all port/pin0</dt> 
 
<dt>-w, --write &lt;v&gt;: write value port direction specified by last -n argument with value&lt;v&gt;[0,1]0</dt> 
 
<dt>[-s serial_number_64bits]: Open board with specified 64bits serial number.0</dt> 

</dl> <h2>Examples</h2>
<dl> 
<dt>&lt;command&gt; -p 0 -n 12 -r # reads gpio port direction from port 0 pin number 120</dt> 
 
<dt>&lt;command&gt; -r # reads gpio direction all pins on all ports0</dt> 
 
<dt>&lt;command&gt; -p 0 -n 10 -w 1 # writes gpio direction port 0 pin number 10 with 1(output) decimal0</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Airspy web page: <b>http://airspy.com/</b></p>
<p>Other airspy programs:</p>
<p>airspy_info(1), airspy_si5351c(1), airspy_spiflash(1), airspy_gpio(1), airspy_gpiodir(1), airspy_lib_version(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
