---
title: "airspy_spiflash(1)"
name: "airspy_spiflash"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airspy_spiflash/"
description: "airspy_spiflash – program Flash"
---

<p>airspy_spiflash – program Flash</p> <h2>DESCRIPTION</h2>
<p>The Airspy is a tiny and efficient software defined radio receiver.</p>
<p>This application lets the user configure the on-board Flash.</p> <h2>SYNOPSIS</h2>
<pre><code>airspy_spiflash [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-a, --address &lt;n&gt;: starting address (default: 0)</dt> 
 
<dt>-l, --length &lt;n&gt;: number of bytes to read (default: 0)</dt> 
 
<dt>-r &lt;filename&gt;: Read data into file (SPIFI@0x80000000).</dt> 
 
<dt>-w &lt;filename&gt;: Write data from file.</dt> 
 
<dt>[-s serial_number_64bits]: Open board with specified 64bits serial number.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Airspy web page: <b>http://airspy.com/</b></p>
<p>Other airspy programs:</p>
<p>airspy_info(1), airspy_rx(1), airspy_si5351c(1), airspy_r820t(1), airspy_gpio(1), airspy_gpiodir(1), airspy_lib_version(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
