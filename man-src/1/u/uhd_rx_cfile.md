---
title: "uhd_rx_cfile(1)"
name: "uhd_rx_cfile"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_rx_cfile/"
description: "uhd_rx_cfile – Save UHD received data"
---

<p>uhd_rx_cfile – Save UHD received data</p> <h2>SYNOPSIS</h2>
<pre><code>uhd_rx_cfile: [options] output_filename</code></pre><h2>DESCRIPTION</h2>
<p>Save I&amp;Q data to a complex file for later use.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-a</b> ARGS, <b>--args</b>=<i>ARGS</i></dt> 
<dd>UHD device address args , [default=]</dd> 
<dt><b>--spec</b>=<i>SPEC</i></dt> 
<dd>Subdevice of UHD device where appropriate</dd> 
<dt><b>-A</b> ANTENNA, <b>--antenna</b>=<i>ANTENNA</i></dt> 
<dd>select Rx Antenna where appropriate</dd> 
<dt><b>--samp-rate</b>=<i>SAMP_RATE</i></dt> 
<dd>set sample rate (bandwidth) [default=1000000.0]</dd> 
<dt><b>-f</b> FREQ, <b>--freq</b>=<i>FREQ</i></dt> 
<dd>set frequency to FREQ</dd> 
<dt><b>-g</b> GAIN, <b>--gain</b>=<i>GAIN</i></dt> 
<dd>set gain in dB (default is midpoint)</dd> 
<dt><b>-s</b>, <b>--output-shorts</b></dt> 
<dd>output interleaved shorts instead of complex floats</dd> 
<dt><b>-N</b> NSAMPLES, <b>--nsamples</b>=<i>NSAMPLES</i></dt> 
<dd>number of samples to collect [default=+inf]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>--lo-offset</b>=<i>LO_OFFSET</i></dt> 
<dd>set daughterboard LO offset to OFFSET [default=hw default]</dd>
</dl> <h2>SEE ALSO</h2>
<p>uhd_fft(1) uhd_rx_nogui(1) uhd_siggen(1) uhd_siggen_gui(1)</p>
