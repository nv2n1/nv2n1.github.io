---
title: "hackrf_cpldjtag(1)"
name: "hackrf_cpldjtag"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_cpldjtag/"
description: "hackrf_cpldjtag – program CPLD"
---

<p>hackrf_cpldjtag – program CPLD</p> <h2>DESCRIPTION</h2>
<p>The HackRF project started by Michael Ossmann and Jared Boone to build software radio peripheral using Free Software and Free Hardware design. Care was taken to only use electronic components with published documentation (no NDAs!) and to avoid software libraries without open source licenses.</p>
<p>Jawbreaker is the first complete HackRF platform, a wideband software radio transceiver with a USB interface.</p>
<p>This application lets the user configure the on-board CPLD.</p> <h2>SYNOPSIS</h2>
<pre><code>hackrf_cpldjtag -x &lt;filename&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>: this help</p>
<p><b>-x</b>, <b>--xsvf</b> &lt;filename&gt;: XSVF file to be written to CPLD.</p>
<p><b>-d</b>, <b>--device</b> &lt;serialnumber&gt;: Serial number of device, if multiple devices</p> <h2>SEE ALSO</h2>
<p>Great Scott Gadgets HackRF web page: <b>http://greatscottgadgets.com/hackrf/</b></p>
<p>Other hackrf programs:</p>
<p>hackrf_debug(1), hackrf_info(1), hackrf_spiflash(1), hackrf_transfer(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
