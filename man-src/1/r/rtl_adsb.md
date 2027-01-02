---
title: "rtl_adsb(1)"
name: "rtl_adsb"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtl_adsb/"
description: "rtl_adsb – a simple ADS-B decoder"
---

<p>rtl_adsb – a simple ADS-B decoder</p> <h2>DESCRIPTION</h2>
<p>Uses a re-purposed DVB-T receiver as a software defined radio to receive and decode ADS-B data.	Written by Kyle Keen and incorporated in the osmocom rtl-sdr project.</p>
<p>Automatic dependent surveillance-broadcast, ADS-B, consists of position and other status data transmitted by aircraft in support of air traffic control in order to improve safety of flight.</p>
<p>Much software is available for the RTL2832. Most of the user-level packages rely on the librtlsdr library which comes as part of the rtl-sdr codebase. This codebase contains both the library itself and also a number of command line tools such as rtl_test, rtl_sdr, rtl_tcp, and rtl_fm. These command line tools use the library to test for the existence of RTL2832 devices and to perform basic data transfer functions to and from the device.</p>
<p>Because most of the RTL2832 devices are connected using USB, the librtlsdr library depends on the libusb library to communicate with the device.</p> <h2>USAGE</h2>
<p>With a suitable antenna for receiving the 1090 MHz signal attached to the rtl-sdr supported device, this program will output the data decoded from that signal.</p> <h2>SYNOPSIS</h2>
<pre><code>rtl_adsb [-R] [-g gain] [-p ppm] [output file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-V verbove output (default: off)</dt> 
 
<dt>-S show short frames (default: off)</dt> 
 
<dt>-Q quality (0: no sanity checks, 0.5: half bit, 1: one bit (default), 2: two bits)</dt> 
 
<dt>-e allowed_errors (default: 5)</dt> 
 
<dt>-g tuner_gain (default: automatic)</dt> 
 
<dt>-p ppm_error (default: 0)</dt> 
 
<dt>tfilename</dt> 
<dd>(a '-' dumps samples to stdout) <br/> (omitting the filename also uses stdout)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Streaming with netcat:</dt> 
<dd>rtl_adsb | netcat -lp 8080 <p> <br/> while true; do rtl_adsb | nc -lp 8080; done</p> </dd> 
<dt>Streaming with socat:</dt> 
<dd>rtl_adsb | socat -u - TCP4:sdrsharp.com:47806</dd>
</dl> <h2>SEE ALSO</h2>
<p>RTL-SDR wiki documentation: <b>http://sdr.osmocom.org/trac/wiki/rtl-sdr</b></p>
<p>Other rtl-sdr programs:</p>
<p>rtl_eeprom(1), rtl_fm(1), rtl_sdr(1), rtl_tcp(1), rtl_test(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
