---
title: "miri_fm(1)"
name: "miri_fm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miri_fm/"
description: "miri_fm – a simple narrow band FM demodulator for Mirics based receivers"
---

<p>miri_fm – a simple narrow band FM demodulator for Mirics based receivers</p> <h2>DESCRIPTION</h2>
<p>Software for the Mirics MSi2500 + MSi001 SDR platform</p>
<p>written because people could not do real time FM demod on Atom hardware with GNU radio based on rtl_sdr.c and rtl_tcp.c</p> <h2>USAGE</h2>
<p>This program captures information from a band of frequencies and outputs the data in a form useful to other software radio programs.</p> <h2>SYNOPSIS</h2>
<pre><code>miri_fm [-f freq] [OPTIONS] [output file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f frequency_to_tune_to [Hz]</dt> 
 
<dt> use multiple -f for scanning (requires squelch)</dt> 
 
<dt> ranges supported, -f 118M:137M:25k</dt> 
 
<dt>-M modulation (default: fm)</dt> 
 
<dt> fm, wbfm, raw, am, usb, lsb</dt> 
 
<dt> wbfm == -M fm -s 170k -o 4 -A fast -r 32k -l 0 -E deemp</dt> 
 
<dt> raw mode outputs 2x16 bit IQ pairs</dt> 
 
<dt>-s sample_rate (default: 24 kHz)</dt> 
 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-T device_type device variant (default: 0)</dt> 
 
<dt> 0: Default</dt> 
 
<dt> 1: SDRPlay</dt> 
 
<dt>-g tuner_gain (default: automatic)</dt> 
 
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
 
<dt>-l squelch_level (default: 0/off)</dt> 
 
<dt>-o oversampling (default: 1, 4 recommended)</dt> 
 
<dt>-p ppm_error (default: 0)</dt> 
 
<dt>-E enable_option (default: none)</dt> 
 
<dt> use multiple -E to enable multiple options</dt> 
 
<dt> edge: enable lower edge tuning</dt> 
 
<dt> dc: enable dc blocking filter</dt> 
 
<dt> deemp: enable de-emphasis filter</dt> 
 
<dt> direct: enable direct sampling</dt> 
 
<dt> offset: enable offset tuning</dt> 
 
<dt>filename ('-' means stdout)</dt> 
 
<dt> omitting the filename also uses stdout</dt> 

</dl> <h2>EXPERIMENTAL OPTIONS</h2>
<dl> 
<dt>-r resample_rate (default: none / same as -s)</dt> 
 
<dt>-t squelch_delay (default: 10)</dt> 
 
<dt> +values will mute/scan, -values will exit</dt> 
 
<dt>-F fir_size (default: off)</dt> 
 
<dt> enables low-leakage downsample filter</dt> 
 
<dt> size can be 0 or 9. 0 has bad roll off</dt> 
 
<dt>-A std/fast/lut choose atan math (default: std)</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Produces signed 16 bit ints, use Sox or aplay to hear them.</dt> 
 
<dt>miri_fm ... | play -t raw -r 24k -es -b 16 -c 1 -V1 -</dt> 
 
<dt> | aplay -r 24k -f S16_LE -t raw -c 1</dt> 
 
<dt> -M wbfm | play -r 32k ...</dt> 
 
<dt> -s 22050 | multimon -t raw /dev/stdin</dt> 

</dl>
<p>If the device can't be opened, make sure you have the appropriate rights to access the device (install udev-rules from the repository, or run it as root).</p> <h2>SEE ALSO</h2>
<p>miri_sdr(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2023 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
