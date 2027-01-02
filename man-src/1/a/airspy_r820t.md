---
title: "airspy_r820t(1)"
name: "airspy_r820t"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airspy_r820t/"
description: "airspy_r820t – The Airspy is a tiny and efficient software defined radio receiver."
---

<p>airspy_r820t – The Airspy is a tiny and efficient software defined radio receiver.</p>
<p>This application lets the user probe the device and show configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>airspy_info</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-n --register &lt;n&gt; # set register &lt;n&gt; for subsequent read/write operations</dt> 
 
<dt>-r --read # read register specified by last -n argument, or all registers</dt> 
 
<dt>-w --write &lt;v&gt; # write register specified by last -n argument with value &lt;v&gt;[0,255]</dt> 
 
<dt>-c --config # configure registers to r820t default mode for test</dt> 
 
<dt>[-s serial_number_64bits]: Open board with specified 64bits serial number.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Airspy web page: <b>http://airspy.com/</b></p>
<p>Other airspy programs:</p>
<p>airspy_info(1), airspy_rx(1), airspy_si5351c(1), airspy_spiflash(1), airspy_gpio(1), airspy_gpiodir(1), airspy_lib_version(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
