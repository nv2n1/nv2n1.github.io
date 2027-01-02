---
title: "airspy_rx(1)"
name: "airspy_rx"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airspy_rx/"
description: "airspy_rx – probe device and show configuration"
---

<p>airspy_rx – probe device and show configuration</p> <h2>DESCRIPTION</h2>
<p>The Airspy is a tiny and efficient software defined radio receiver.</p>
<p>This application lets the user probe the device and show configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>airspy_rx</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-r &lt;filename&gt; # Receive data into file.</dt> 
 
<dt>-w # Receive data into file with WAV header and automatic name.</dt> 
 
<dt>[-s sn] # -s serial_number_64bits]: Open device with specified 64bits serial number</dt> 
 
<dt># This is for SDR# compatibility and may not work with other software.</dt> 
 
<dt>[-p packing] # Set packing for samples. 1=enabled(12bits packed), 0=disabled(default 16bits not packed)</dt> 
 
<dt>[-f set_freq_hz] # Set Freq in Hz between [24MHz, 1750MHz].</dt> 
 
<dt>[-a sample_rate] # Set sample rate (10 and 2.5 MSPS for older firmware versions.)</dt> 
 
<dt>[-t sample_type] # Set sample type, 0=FLOAT32_IQ, 1=FLOAT32_REAL, 2=INT16_IQ(default), 3=INT16_REAL, 4=U16_REAL</dt> 
 
<dt>[-b biast] # Set Bias Tee, 1=enabled, 0=disabled(default)</dt> 
 
<dt>[-v gain] # Set VGA gain, 0-15 (default 0)</dt> 
 
<dt>[-m gain] # Set Mixer gain, 0-15 (default 8)</dt> 
 
<dt>[-l gain] # Set LNA gain, 0-14 (default 8)</dt> 
 
<dt>[-n num_samples] # Number of samples to transfer (default is unlimited).</dt> 
 
<dt>-d # Verbose mode.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Airspy web page: <b>http://airspy.com/</b></p>
<p>Other airspy programs:</p>
<p>airspy_info(1), airspy_si5351c(1), airspy_spiflash(1), airspy_gpio(1), airspy_gpiodir(1), airspy_lib_version(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
