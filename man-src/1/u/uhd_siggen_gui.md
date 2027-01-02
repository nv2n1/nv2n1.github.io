---
title: "uhd_siggen_gui(1)"
name: "uhd_siggen_gui"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_siggen_gui/"
description: "uhd_siggen_gui – GNU Radio signal generator using UHD hardware"
---

<p>uhd_siggen_gui – GNU Radio signal generator using UHD hardware</p> <h2>SYNOPSIS</h2>
<pre><code>uhd_siggen_gui: [options]</code></pre><h2>DESCRIPTION</h2>
<p>GUI to allow UHD supported hardware to be a signal generator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-a</b> ARGS, <b>--args</b>=<i>ARGS</i></dt> 
<dd>UHD device address args , [default=]</dd> 
<dt><b>--spec</b>=<i>SPEC</i></dt> 
<dd>Subdevice of UHD device where appropriate</dd> 
<dt><b>-A</b> ANTENNA, <b>--antenna</b>=<i>ANTENNA</i></dt> 
<dd>select Rx Antenna where appropriate</dd> 
<dt><b>-s</b> SAMP_RATE, <b>--samp-rate</b>=<i>SAMP_RATE</i></dt> 
<dd>set sample rate (bandwidth) [default=1000000.0]</dd> 
<dt><b>-g</b> GAIN, <b>--gain</b>=<i>GAIN</i></dt> 
<dd>set gain in dB (default is midpoint)</dd> 
<dt><b>-f</b> FREQ, <b>--tx-freq</b>=<i>FREQ</i></dt> 
<dd>Set carrier frequency to FREQ [default=mid-point]</dd> 
<dt><b>-x</b> WAVEFORM_FREQ, <b>--waveform-freq</b>=<i>WAVEFORM_FREQ</i></dt> 
<dd>Set baseband waveform frequency to FREQ [default=0]</dd> 
<dt><b>-y</b> WAVEFORM2_FREQ, <b>--waveform2-freq</b>=<i>WAVEFORM2_FREQ</i></dt> 
<dd>Set 2nd waveform frequency to FREQ [default=none]</dd> 
<dt><b>--sine</b></dt> 
<dd>Generate a carrier modulated by a complex sine wave</dd> 
<dt><b>--const</b></dt> 
<dd>Generate a constant carrier</dd> 
<dt><b>--offset</b>=<i>OFFSET</i></dt> 
<dd>Set waveform phase offset to OFFSET [default=0]</dd> 
<dt><b>--gaussian</b></dt> 
<dd>Generate Gaussian random output</dd> 
<dt><b>--uniform</b></dt> 
<dd>Generate Uniform random output</dd> 
<dt><b>--2tone</b></dt> 
<dd>Generate Two Tone signal for IMD testing</dd> 
<dt><b>--sweep</b></dt> 
<dd>Generate a swept sine wave</dd> 
<dt><b>--amplitude</b>=<i>AMPL</i></dt> 
<dd>Set output amplitude to AMPL (0.0-1.0) [default=0.15]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose console output [default=False]</dd>
</dl> <h2>SEE ALSO</h2>
<p>uhd_siggen(1)</p>
