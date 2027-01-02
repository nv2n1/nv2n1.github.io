---
title: "rtl_fm(1)"
name: "rtl_fm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtl_fm/"
description: "rtl_fm – a simple FM demodulator for RTL2832 based DVB-T receivers"
---

<p>rtl_fm – a simple FM demodulator for RTL2832 based DVB-T receivers</p> <h2>DESCRIPTION</h2>
<p>Uses a re-purposed DVB-T receiver as a software defined radio to receive narrow band FM signals and demodulate to audio. Written for and incorporated in the osmocom rtl-sdr project.</p>
<p>Narrowband FM is commonly used by public service agencies and commercial dispatch operations in the VHF and UHF bands. Also can demodulate Wideband FM, as found in the 88-108 MHz FM broadcast band. Experimental options include AM, LSB, USB and DSB demodulation.</p>
<p>Much software is available for the RTL2832. Most of the user-level packages rely on the librtlsdr library which comes as part of the rtl-sdr codebase. This codebase contains both the library itself and also a number of command line tools such as rtl_test, rtl_sdr, rtl_tcp, and rtl_fm. These command line tools use the library to test for the existence of RTL2832 devices and to perform basic data transfer functions to and from the device.</p>
<p>Because most of the RTL2832 devices are connected using USB, the librtlsdr library depends on the libusb library to communicate with the device.</p> <h2>USAGE</h2>
<p>With a suitable antenna for receiving the signal attached to the rtl-sdr supported device, this program will output the digital audio data decoded from that signal. The data can be listened to by piping to Sox or aplay applications to play the stream on the computer sound card.</p> <h2>SYNOPSIS</h2>
<pre><code>rtl_fm [-f freq] [-options] [filename]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f frequency_to_tune_to [Hz]</dt> 
<dd>use multiple -f for scanning, (requires squelch) <br/> ranges supported, -f 118M:137M:25k</dd> 
<dt>[-M modulation (default: fm)]</dt> 
<dd>fm, wbfm, raw, am, usb, lsb <br/> wbfm == -M fm -s 170k -o 4 -A fast -r 32k -l 0 -E deemp <br/> raw mode outputs 2x16 bit IQ pairs</dd> 
<dt>-s sample_rate (default: 24k)</dt> 
 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-g tuner_gain (default: automatic)</dt> 
 
<dt>-l squelch_level (default: 0/off)</dt> 
 
<dt>-o oversampling (default: 1, 4 recommended)</dt> 
<dd>for fm squelch is inverted</dd> 
<dt>[-o oversampling (default: 1, 4 recommended)]</dt> 
 
<dt>-p ppm_error (default: 0)</dt> 
 
<dt>[-E enable_option (default: none)]</dt> 
<dd>use multiple -E to enable multiple options <br/> edge: enable lower edge tuning <br/> dc: enable dc blocking filter <br/> deemp: enable de-emphasis filter <br/> direct: enable direct sampling <br/> offset: enable offset tuning</dd> 
<dt>filename ('-' means stdout)</dt> 
<dd>omitting the filename also uses stdout</dd>
</dl> <h2>Experimental options</h2>
<dl> 
<dt>[-r resample_rate (default: none / same as -s)]</dt> 
 
<dt>[-t squelch_delay (default: 10)]</dt> 
<dd>+values will mute/scan, -values will exit</dd> 
<dt>[-F fir_size (default: off)]</dt> 
<dd>enables low-leakage downsample filter <br/> size can be 0 or 9. 0 has bad roll off</dd> 
<dt>-A std/fast/lut choose atan math (default: std)</dt> 
 
<dt>filename</dt> 
<dd>(a '-' dumps samples to stdout) <br/> (omitting the filename also uses stdout)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Produces signed 16 bit ints, use Sox or aplay to hear them.</p>
<dl> 
<dt>rtl_fm ... - | play -t raw -r 24k -es -b 16 -c 1 -V1 -</dt> 
<dd>| aplay -r 24k -f S16_LE -t raw -c 1 <br/> -M wbfm | play -r 32k ...</dd> 
<dt>rtl_fm ... -s 22050 - | multimon -t raw /dev/stdin</dt> 

</dl> <h2>SEE ALSO</h2>
<p>RTL-SDR wiki documentation: <b>http://sdr.osmocom.org/trac/wiki/rtl-sdr</b></p>
<p>Rtl_fm Guide: <b>http://kmkeen.com/rtl-demod-guide/</b></p>
<p><a href="/docs/linux/man/1-sox/">sox</a>(1), <a href="/docs/linux/man/1-play/">play</a>(1), <a href="/docs/linux/man/1-aplay/">aplay</a>(1)</p>
<p>Other rtl-sdr programs:</p>
<p>rtl_adsb(1), rtl_eeprom(1), rtl_sdr(1), rtl_tcp(1), rtl_test(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
