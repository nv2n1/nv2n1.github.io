---
title: "gr_plot_psd(1)"
name: "gr_plot_psd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gr_plot_psd/"
description: "gr_plot_psd – GNU Radio power spectrum plotting"
---

<p>gr_plot_psd – GNU Radio power spectrum plotting</p> <h2>SYNOPSIS</h2>
<pre><code>gr_plot_psd: [options] input_filename</code></pre><h2>DESCRIPTION</h2>
<p>Takes a GNU Radio binary file (with specified data type using <b>--data-type</b>) and displays the I&amp;Q data versus time as well as the power spectral density (PSD) plot. The y-axis values are plotted assuming volts as the amplitude of the I&amp;Q streams and converted into dBm in the frequency domain (the 1/N power adjustment out of the FFT is performed internally). The script plots a certain block of data at a time, specified on the command line as <b>-B</b> or <b>--block</b>. The start position in the file can be set by specifying <b>-s</b> or <b>--start</b> and defaults to 0 (the start of the file). By default, the system assumes a sample rate of 1, so in time, each sample is plotted versus the sample number. To set a true time and frequency axis, set the sample rate (<b>-R</b> or <b>--sample-rate</b>) to the sample rate used when capturing the samples. Finally, the size of the FFT to use for the PSD and spectrogram plots can be set independently with <b>--psd-size</b> and <b>--spec-size</b>, respectively. The spectrogram plot does not display by default and is turned on with <b>-S</b> or <b>--enable-spec</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> DATA_TYPE, <b>--data-type</b>=<i>DATA_TYPE</i></dt> 
<dd>Specify the data type (complex64, float32, (u)int32, (u)int16, (u)int8) [default=complex64]</dd> 
<dt><b>-B</b> BLOCK, <b>--block</b>=<i>BLOCK</i></dt> 
<dd>Specify the block size [default=8192]</dd> 
<dt><b>-s</b> START, <b>--start</b>=<i>START</i></dt> 
<dd>Specify where to start in the file [default=0]</dd> 
<dt><b>-R</b> SAMPLE_RATE, <b>--sample-rate</b>=<i>SAMPLE_RATE</i></dt> 
<dd>Set the sampler rate of the data [default=1.0]</dd> 
<dt><b>--psd-size</b>=<i>PSD_SIZE</i></dt> 
<dd>Set the size of the PSD FFT [default=1024]</dd> 
<dt><b>--spec-size</b>=<i>SPEC_SIZE</i></dt> 
<dd>Set the size of the spectrogram FFT [default=256]</dd> 
<dt><b>-S</b>, <b>--enable-spec</b></dt> 
<dd>Turn on plotting the spectrogram [default=False]</dd>
</dl> <h2>SEE ALSO</h2>
<p>gr_plot_psd_c(1) gr_plot_psd_f(1)</p>
