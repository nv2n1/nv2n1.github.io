---
title: "gr_plot_fft(1)"
name: "gr_plot_fft"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gr_plot_fft/"
description: "gr_plot_fft – Frequency domain GNU Radio plotting"
---

<p>gr_plot_fft – Frequency domain GNU Radio plotting</p> <h2>SYNOPSIS</h2>
<pre><code>gr_plot_fft: [options] input_filename</code></pre><h2>DESCRIPTION</h2>
<p>Takes a GNU Radio complex binary file and displays the I&amp;Q data versus time as well as the frequency domain (FFT) plot. The y-axis values are plotted assuming volts as the amplitude of the I&amp;Q streams and converted into dBm in the frequency domain (the 1/N power adjustment out of the FFT is performed internally). The script plots a certain block of data at a time, specified on the command line as <b>-B</b> or <b>--block</b>. This value defaults to 1000. The start position in the file can be set by specifying <b>-s</b> or <b>--start</b> and defaults to 0 (the start of the file). By default, the system assumes a sample rate of 1, so in time, each sample is plotted versus the sample number. To set a true time and frequency axis, set the sample rate (<b>-R</b> or <b>--sample-rate</b>) to the sample rate used when capturing the samples.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> DATA_TYPE, <b>--data-type</b>=<i>DATA_TYPE</i></dt> 
<dd>Specify the data type (complex64, float32, (u)int32, (u)int16, (u)int8) [default=complex64]</dd> 
<dt><b>-B</b> BLOCK, <b>--block</b>=<i>BLOCK</i></dt> 
<dd>Specify the block size [default=1000]</dd> 
<dt><b>-s</b> START, <b>--start</b>=<i>START</i></dt> 
<dd>Specify where to start in the file [default=0]</dd> 
<dt><b>-R</b> SAMPLE_RATE, <b>--sample-rate</b>=<i>SAMPLE_RATE</i></dt> 
<dd>Set the sampler rate of the data [default=1.0]</dd>
</dl> <h2>SEE ALSO</h2>
<p>gr_plot_fft_c(1) gr_plot_fft_f(1)</p>
