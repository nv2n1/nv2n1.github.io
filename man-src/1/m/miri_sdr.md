---
title: "miri_sdr(1)"
name: "miri_sdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miri_sdr/"
description: "miri_sdr – an I/Q recorder for Mirics SDR devices"
---

<p>miri_sdr – an I/Q recorder for Mirics SDR devices</p> <h2>DESCRIPTION</h2>
<p>Software for the Mirics MSi2500 + MSi001 SDR platform</p>
<p>In-Phase and Quadrature Phase data can faithfully represent all of the information in a band of frequencies centered on a carrier signal frequency.</p> <h2>USAGE</h2>
<p>This program captures information from a band of frequencies and outputs the data in a form useful to other software radio programs.</p> <h2>SYNOPSIS</h2>
<pre><code>mirisdr [-f freq] [OPTIONS] [output file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f frequency_to_tune_to [Hz]</dt> 
 
<dt>-m sample format (default: auto)</dt> 
 
<dt> 504: S8 (fastest)</dt> 
 
<dt> 384: S10 +2bits</dt> 
 
<dt> 252: S14</dt> 
 
<dt>-e USB transfer mode (default: 1)</dt> 
 
<dt> 1: Isochronous (maximum 196.608 Mbit/s)</dt> 
 
<dt> 2: Bulk (maximum 333Mbit/s, depends on controller type)</dt> 
 
<dt>-i IF mode (default: ZERO)</dt> 
 
<dt> 0: ZERO</dt> 
 
<dt> 450000: 450 kHz</dt> 
 
<dt> 1620000: 1620kHz</dt> 
 
<dt> 2048000: 2048kHz</dt> 
 
<dt>-w BW mode (default: 8MHz)</dt> 
 
<dt> 200000: 200kHz</dt> 
 
<dt> 300000: 300kHz</dt> 
 
<dt> 600000: 600kHz</dt> 
 
<dt> 1536000: 1536kHz</dt> 
 
<dt> 5000000: 5MHz</dt> 
 
<dt> 6000000: 6MHz</dt> 
 
<dt> 7000000: 7MHz</dt> 
 
<dt> 8000000: 8MHz</dt> 
 
<dt>-s samplerate (default: 2048000 Hz)</dt> 
 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-T device_type device variant (default: 0)</dt> 
 
<dt> 0: Default</dt> 
 
<dt> 1: SDRPlay</dt> 
 
<dt>-g gain (default: 0 for auto)</dt> 
 
<dt>-b output_block_size (default: 16 * 16384)</dt> 
 
<dt>-S force sync output (default: async)</dt> 
 
<dt>filename</dt> 
<dd>(a '-' dumps samples to stdout)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Example: To tune to 392.0 MHz, and set the sample-rate to 1.8 MS/s, use:</dt> 
<dd>./mirisdr /tmp/capture.bin -s 1.8e6 -f 392e6</dd>
</dl>
<p>to record samples to a file or to forward the data to a fifo.</p>
<p>If the device can't be opened, make sure you have the appropriate rights to access the device (install udev-rules from the repository, or run it as root).</p> <h2>SEE ALSO</h2>
<p>miri_fm(1), gnuradio(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013.2023 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
