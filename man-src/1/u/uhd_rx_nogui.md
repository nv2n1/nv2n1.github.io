---
title: "uhd_rx_nogui(1)"
name: "uhd_rx_nogui"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_rx_nogui/"
description: "uhd_rx_nogui – GNU Radio receiver"
---

<p>uhd_rx_nogui – GNU Radio receiver</p> <h2>SYNOPSIS</h2>
<pre><code>uhd_rx_nogui.py [options]</code></pre><h2>DESCRIPTION</h2>
<p>Command line GNU Radio receiver that takes signal from a UHD peripheral receiver and sends demodulated audio to the sound device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-a</b> ARGS, <b>--args</b>=<i>ARGS</i></dt> 
<dd>UHD device address args , [default=]</dd> 
<dt><b>--spec</b>=<i>SPEC</i></dt> 
<dd>Subdevice of UHD device where appropriate</dd> 
<dt><b>-A</b> ANTENNA, <b>--antenna</b>=<i>ANTENNA</i></dt> 
<dd>select Rx Antenna where appropriate [default=none]</dd> 
<dt><b>-f</b> Hz, <b>--frequency</b>=<i>Hz</i></dt> 
<dd>set receive frequency to Hz [default=none]</dd> 
<dt><b>-c</b> Hz, <b>--calibration</b>=<i>Hz</i></dt> 
<dd>set frequency offset to Hz [default=0.0]</dd> 
<dt><b>-g</b> dB, <b>--gain</b>=<i>dB</i></dt> 
<dd>set RF gain [default is midpoint]</dd> 
<dt><b>-m</b> TYPE, <b>--modulation</b>=<i>TYPE</i></dt> 
<dd>set modulation type (AM,FM) [default=none]</dd> 
<dt><b>-o</b> RATE, <b>--output-rate</b>=<i>RATE</i></dt> 
<dd>set audio output rate to RATE [default=32000]</dd> 
<dt><b>-r</b> dB, <b>--rf-squelch</b>=<i>dB</i></dt> 
<dd>set RF squelch to dB [default=-50.0]</dd> 
<dt><b>-p</b> FREQ, <b>--ctcss</b>=<i>FREQ</i></dt> 
<dd>set CTCSS squelch to FREQ [default=none]</dd> 
<dt><b>-O</b> AUDIO_OUTPUT, <b>--audio-output</b>=<i>AUDIO_OUTPUT</i></dt> 
<dd>pcm device name. E.g., hw:0,0 or surround51 or /dev/dsp</dd>
</dl> <h2>SEE ALSO</h2>
<p>uhd_fft(1) uhd_rx_cfile(1) uhd_siggen(1) uhd_siggen_gui(1)</p>
