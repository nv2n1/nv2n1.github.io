---
title: "hackrf_transfer(1)"
name: "hackrf_transfer"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hackrf_transfer/"
description: "hackrf_transfer – file based transmit and receive sdr"
---

<p>hackrf_transfer – file based transmit and receive sdr</p> <h2>DESCRIPTION</h2>
<p>The HackRF project started by Michael Ossmann and Jared Boone to build software radio peripheral using Free Software and Free Hardware design. Care was taken to only use electronic components with published documentation (no NDAs!) and to avoid software libraries without open source licenses.</p>
<p>Jawbreaker is the first complete HackRF platform, a wideband software radio transceiver with a USB interface.</p>
<p>This application lets the user receive data from RF and transmit data to RF.</p> <h2>SYNOPSIS</h2>
<pre><code>hackrf_transfer [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-h # this help</dt> 
 
<dt>[-d serial_number] # Serial number of desired HackRF.</dt> 
 
<dt>-r &lt;filename&gt; # Receive data into file (use '-' for stdout).</dt> 
 
<dt>-t &lt;filename&gt; # Transmit data from file (use '-' for stdin).</dt> 
 
<dt>-w # Receive data into file with WAV header and automatic name.</dt> 
 
<dt> # This is for SDR# compatibility and may not work with other software.</dt> 
 
<dt>[-f set_freq_hz] # Set Freq in Hz [1MHz to 6000MHz supported, 0MHz to 7250MHz forceable].</dt> 
 
<dt>[-i if_freq_hz] # Intermediate Frequency (IF) in Hz [2170MHz to 2740MHz supported, 2000MHz to 3000MHz forceable].</dt> 
 
<dt>[-o lo_freq_hz] # Front-end Local Oscillator (LO) frequency in Hz [84MHz to 5400MHz].</dt> 
 
<dt>[-m image_reject] # Image rejection filter selection, 0=bypass, 1=low pass, 2=high pass.</dt> 
 
<dt>[-a set_amp] # RX/TX RF amplifier 1=Enable, 0=Disable.</dt> 
 
<dt>[-p antenna_enable] # Antenna port power, 1=Enable, 0=Disable.</dt> 
 
<dt>[-l gain_db] # RX LNA (IF) gain, 0-40dB, 8dB steps</dt> 
 
<dt>[-g gain_db] # RX VGA (baseband) gain, 0-62dB, 2dB steps</dt> 
 
<dt>[-x gain_db] # TX VGA (IF) gain, 0-47dB, 1dB steps</dt> 
 
<dt>[-s sample_rate_hz] # Sample rate in Hz (2-20MHz supported, default 10MHz).</dt> 
 
<dt>[-F force] # Force use of parameters outside supported ranges.</dt> 
 
<dt>[-n num_samples] # Number of samples to transfer (default is unlimited).</dt> 
 
<dt>[-S buf_size] # Enable receive streaming with buffer size buf_size.</dt> 
 
<dt>[-B] # Print buffer statistics during transfer</dt> 
 
<dt>[-c amplitude] # CW signal source mode, amplitude 0-127 (DC value to DAC).</dt> 
 
<dt>[-R] # Repeat TX mode (default is off)</dt> 
 
<dt>[-C ppm] # Set Internal crystal clock error in ppm.</dt> 
 
<dt>[-H] # Synchronize RX/TX to external trigger input.</dt> 
 
<dt>[-b baseband_filter_bw_hz] # Set baseband filter bandwidth in Hz.</dt> 

</dl>
<p> <br/> Possible values: <br/> 1.75/2.5/3.5/5/5.5/6/7/8/9/10/12/14/15/20/24/28MHz, <br/> default &lt; sample_rate_hz.</p> <h2>SEE ALSO</h2>
<p>Great Scott Gadgets HackRF web page: <b>http://greatscottgadgets.com/hackrf/</b></p>
<p>Other hackrf programs:</p>
<p>hackrf_cpldjtag(1), hackrf_debug(1), hackrf_info(1), hackrf_spiflash(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
