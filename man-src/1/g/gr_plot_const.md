---
title: "gr_plot_const(1)"
name: "gr_plot_const"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gr_plot_const/"
description: "gr_plot_const – constellation plot of I&Q data using GNU Radio"
---

<p>gr_plot_const – constellation plot of I&amp;Q data using GNU Radio</p> <h2>SYNOPSIS</h2>
<pre><code>gr_plot_const: [options] input_filename</code></pre><h2>DESCRIPTION</h2>
<p>Takes a GNU Radio complex binary file and displays the I&amp;Q data versus time and the constellation plot (I vs. Q). You can set the block size to specify how many points to read in at a time and the start position in the file. By default, the system assumes a sample rate of 1, so in time, each sample is plotted versus the sample number. To set a true time axis, set the sample rate (<b>-R</b> or <b>--sample-rate</b>) to the sample rate used when capturing the samples.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-B</b> BLOCK, <b>--block</b>=<i>BLOCK</i></dt> 
<dd>Specify the block size [default=1000]</dd> 
<dt><b>-s</b> START, <b>--start</b>=<i>START</i></dt> 
<dd>Specify where to start in the file [default=0]</dd> 
<dt><b>-R</b> SAMPLE_RATE, <b>--sample-rate</b>=<i>SAMPLE_RATE</i></dt> 
<dd>Set the sampler rate of the data [default=1.0]</dd>
</dl> <h2>SEE ALSO</h2>
<p>gr_plot_char(1) gr_plot_const(1) gr_plot_fft_c(1) gr_plot_fft_f(1) gr_plot_fft.py(1) gr_plot_float(1) gr_plot_int(1) gr_plot_iq(1) gr_plot_psd_c(1) gr_plot_psd_f(1) gr_plot_qt(1) gr_plot_short(1)</p>
