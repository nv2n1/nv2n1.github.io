---
title: "hackrf_spiflash(1)"
name: "hackrf_spiflash"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_spiflash/"
description: "hackrf_spiflash – program Flash"
---

<p>hackrf_spiflash – program Flash</p> <h2>DESCRIPTION</h2>
<p>The HackRF project started by Michael Ossmann and Jared Boone to build software radio peripheral using Free Software and Free Hardware design. Care was taken to only use electronic components with published documentation (no NDAs!) and to avoid software libraries without open source licenses.</p>
<p>Jawbreaker is the first complete HackRF platform, a wideband software radio transceiver with a USB interface.</p>
<p>This application lets the user configure the on-board Flash.</p> <h2>SYNOPSIS</h2>
<pre><code>hackrf_spiflash [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-help: this help</dt> 
 
<dt>-a, --address &lt;n&gt;: starting address (default: 0)</dt> 
 
<dt>-l, --length &lt;n&gt;: number of bytes to read (default: all</dt> 
 
<dt>-r &lt;filename&gt;: Read data into file.</dt> 
 
<dt>-w &lt;filename&gt;: Write data from file.</dt> 
 
<dt>-no-check: Skip check for firmware compatibility with target device.</dt> 
 
<dt>-device &lt;serialnumber&gt;: Serial number of device, if multiple devices</dt> 
 
<dt>-status: Read SPI flash status registers before other operations.</dt> 
 
<dt>-clear: Clear SPI flash status registers before other operations.</dt> 
 
<dt>-reset: Reset HackRF after other operations.</dt> 
 
<dt>-verbose: Verbose output.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Great Scott Gadgets HackRF web page: <b>http://greatscottgadgets.com/hackrf/</b></p>
<p>Other hackrf programs:</p>
<p>hackrf_cpldjtag(1), hackrf_debug(1), hackrf_info(1), hackrf_transfer(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
