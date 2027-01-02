---
title: "airspyhf_rx(1)"
name: "airspyhf_rx"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airspyhf_rx/"
description: "airspyhf_rx – probe device and show configuration"
---

<p>airspyhf_rx – probe device and show configuration</p> <h2>DESCRIPTION</h2>
<p>The AirspyHF is a tiny and efficient software defined radio receiver.</p>
<p>This application lets the user probe the device and show configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>airspy_rx</code></pre><h2>OPTIONS</h2>
<p>Usage:</p>
<dl> 
<dt><b>-r</b> &lt;filename&gt;</dt> 
<dd>Receive data into the file; stdout emits values on standard output</dd> 
<dt><b>-s</b> &lt;serial number&gt;</dt> 
<dd>Open device with specified 64bits serial number</dd> 
<dt><b>-f</b> &lt;frequency&gt;</dt> 
<dd>Set frequency in MHz between 9 kHz - 31 MHz or 60 - 260 MHz</dd> 
<dt><b>-a</b> &lt;sample_rate&gt;</dt> 
<dd>Set sample rate, at the moment only 768 kS/s supported</dd> 
<dt><b>-n</b> &lt;#samples&gt;</dt> 
<dd>Number of samples to transfer (default is unlimited)</dd> 
<dt><b>-d</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-w</b></dt> 
<dd>Receive data into file with WAV header and automatic name This is for SDR# compatibility and may not work with other software It works even with HDSDR</dd> 
<dt><b>-g</b> on|off</dt> 
<dd>HF AGC on / off</dd> 
<dt><b>-l</b> high|low</dt> 
<dd>HF AGC threshold high / low (when AGC On)</dd> 
<dt><b>-t</b> &lt;value&gt;</dt> 
<dd>HF attenuator value 0..8 (each step increases 6 dB the attenuation)</dd> 
<dt><b>-m</b> on|off</dt> 
<dd>on to activate LNA (preamplifier): +6 dB gain - compensated in digital.</dd> 
<dt><b>-z</b></dt> 
<dd>Do not attempt to use manual AGC/LNA commands (useful in order to avoid errors with old firmware)</dd>
</dl> <h2>SEE ALSO</h2>
<p>AirspyHF web page: <b>https://airspy.com/airspy-hf-plus</b></p>
<p>Other airspyhf programs:</p>
<p>airspyhf_rx(1), airspyhf_gpio(1), airspyhf_lib_version(1), airspyhf_rx(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
