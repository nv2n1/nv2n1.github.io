---
title: "rtl_sdr(1)"
name: "rtl_sdr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtl_sdr/"
description: "rtl-sdr – an I/Q recorder for RTL2832 based DVB-T receivers"
---

<p>rtl-sdr – an I/Q recorder for RTL2832 based DVB-T receivers</p> <h2>DESCRIPTION</h2>
<p>Uses a re-purposed DVB-T receiver as a software defined radio to receive signals in I/Q data form. Written for and incorporated in the osmocom rtl-sdr project.</p>
<p>In-Phase and Quadrature Phase data can faithfully represent all of the information in a band of frequencies centered on a carrier signal frequency.</p>
<p>Much software is available for the RTL2832. Most of the user-level packages rely on the librtlsdr library which comes as part of the rtl-sdr codebase. This codebase contains both the library itself and also a number of command line tools such as rtl_test, rtl_sdr, rtl_tcp, and rtl_fm. These command line tools use the library to test for the existence of RTL2832 devices and to perform basic data transfer functions to and from the device.</p>
<p>Because most of the RTL2832 devices are connected using USB, the librtlsdr library depends on the libusb library to communicate with the device.</p> <h2>USAGE</h2>
<p>This program captures information from a band of frequencies and outputs the data in a form useful to other software radio programs.</p> <h2>SYNOPSIS</h2>
<pre><code>rtl_sdr [-f freq] [OPTIONS] [output file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f frequency_to_tune_to [Hz]</dt> 
 
<dt>-s samplerate (default: 2048000 Hz)</dt> 
 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-g gain (default: 0 for auto)</dt> 
 
<dt>-p ppm_error (default: 0)</dt> 
 
<dt>-b output_block_size (default: 16 * 16384)</dt> 
 
<dt>-n number of samples to read (default: 0, infinite)</dt> 
 
<dt>-S force sync output (default: async)</dt> 
 
<dt>tfilename</dt> 
<dd>(a '-' dumps samples to stdout)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Example: To tune to 392.0 MHz, and set the sample-rate to 1.8 MS/s, use:</dt> 
<dd>./rtl_sdr /tmp/capture.bin -s 1.8e6 -f 392e6</dd>
</dl>
<p>to record samples to a file or to forward the data to a fifo.</p>
<p>If the device can't be opened, make sure you have the appropriate rights to access the device (install udev-rules from the repository, or run it as root).</p> <h2>SEE ALSO</h2>
<p>gnuradio(1)</p>
<p>RTL-SDR wiki documentation: <b>http://sdr.osmocom.org/trac/wiki/rtl-sdr</b></p>
<p>Other rtl-sdr programs:</p>
<p>rtl_adsb(1), rtl_eeprom(1), rtl_fm(1), rtl_power(1), rtl_tcp(1), rtl_test(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
