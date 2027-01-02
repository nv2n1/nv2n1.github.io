---
title: "rtl_eeprom(1)"
name: "rtl_eeprom"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtl_eeprom/"
description: "rtl-eeprom – EEPROM programming tool for RTL2832 based DVB-T receivers"
---

<p>rtl-eeprom – EEPROM programming tool for RTL2832 based DVB-T receivers</p> <h2>DESCRIPTION</h2>
<p>Dumps configuration and also writes EEPROM configuration. Written by Steve Markgraf and incorporated in the osmocom rtl-sdr project.</p>
<p>Use at your own risk, especially -w!</p>
<p>Much software is available for the RTL2832. Most of the user-level packages rely on the librtlsdr library which comes as part of the rtl-sdr codebase. This codebase contains both the library itself and also a number of command line tools such as rtl_test, rtl_sdr, rtl_tcp, and rtl_fm. These command line tools use the library to test for the existence of RTL2832 devices and to perform basic data transfer functions to and from the device.</p>
<p>Because most of the RTL2832 devices are connected using USB, the librtlsdr library depends on the libusb library to communicate with the device.</p> <h2>USAGE</h2>
<p>Writing bad information to the EEPROM will make your device useless.</p> <h2>SYNOPSIS</h2>
<pre><code>rtl_eeprom [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-d device_index (default: 0)</dt> 
 
<dt>-m &lt;str&gt; set manufacturer string</dt> 
 
<dt>-p &lt;str&gt; set product string</dt> 
 
<dt>-s &lt;str&gt; set serial number string</dt> 
 
<dt>-i &lt;0,1&gt; disable/enable IR-endpoint</dt> 
 
<dt>-g &lt;conf&gt; generate default config and write to device</dt> 
<dd>&lt;conf&gt; can be one of: <br/> realtek Realtek default (as without EEPROM) <br/> realtek_oem Realtek default OEM with EEPROM <br/> noxon Terratec NOXON DAB Stick <br/> terratec_black Terratec T Stick Black <br/> terratec_plus Terratec T Stick+ (DVB-T/DAB)</dd> 
<dt>-w &lt;filename&gt; write dumped file to device</dt> 
 
<dt>-r &lt;filename&gt; dump EEPROM to file</dt> 
 
<dt>-h display this help text</dt> 

</dl>
<p>Use on your own risk, especially -w!</p> <h2>SEE ALSO</h2>
<p>RTL-SDR wiki documentation: <b>http://sdr.osmocom.org/trac/wiki/rtl-sdr</b></p>
<p>Other rtl-sdr programs:</p>
<p>rtl_adsb(1), rtl_fm(1), rtl_sdr(1), rtl_tcp(1), rtl_test(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
