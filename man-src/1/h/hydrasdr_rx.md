---
title: "hydrasdr_rx(1)"
name: "hydrasdr_rx"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_rx/"
description: "hydrasdr_rx – Receive data using specified parameters."
---

<p>hydrasdr_rx – Receive data using specified parameters.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<p><b>-r</b> &lt;filename&gt;: Receive data into file. (If filename is &quot;-&quot;, data goes to stdout.)</p>
<p><b>-w</b>: Receive data into file with WAV header and automatic name <br/> This is for SDR++ compatibility and may not work with other software</p>
<p><b>-s</b> [serial_number_64bits]: Open device with specified 64bits serial number</p>
<p><b>-p</b> [packing]: Set packing for samples, <br/> 1=enabled(12bits packed), 0=disabled(default 16bits not packed)</p>
<p><b>-f</b> [frequency_MHz]: Set frequency in MHz between [24, 1850] (default 900 MHz)</p>
<p><b>-a</b> [sample_rate]: Set sample rate</p>
<p><b>-t</b> [sample_type]: Set sample type, <br/> 0=FLOAT32_IQ, 1=FLOAT32_REAL, 2=INT16_IQ(default), 3=INT16_REAL, 4=U16_REAL, 5=RAW</p>
<p><b>-b</b> [biast]: Set Bias Tee, 1=enabled, 0=disabled(default)</p>
<p><b>-v</b> [vga_gain]: Set VGA/IF gain, 0-15 (default 5)</p>
<p><b>-m</b> [mixer_gain]: Set Mixer gain, 0-15 (default 5)</p>
<p><b>-l</b> [lna_gain]: Set LNA gain, 0-14 (default 1)</p>
<p><b>-g</b> [linearity_gain]: Set linearity simplified gain, 0-21</p>
<p><b>-h</b> [sensivity_gain]: Set sensitivity simplified gain, 0-21</p>
<p><b>-n</b> [num_samples]: Number of samples to transfer (default is unlimited)</p>
<p><b>-d</b>: Verbose mode</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
