---
title: "gr_plot(1)"
name: "gr_plot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gr_plot/"
description: "gr_plot – display time series of samples from a file"
---

<p>gr_plot – display time series of samples from a file</p> <h2>DESCRIPTION</h2>
<p>Show data captured using the gnuradio file sink.</p>
<p>usage: gr_plot [-h]</p>
<dl> 
 
<dd>[-d {complex64,float32,uint32,int32,uint16,int16,uint8,int8}] [-B BLOCK] [-s START] [-R SAMPLE_RATE] FILE [FILE ...]</dd>
</dl>
<p>Takes a GNU Radio binary file and displays the samples versus time. You can set the block size to specify how many points to read in at a time and the start position in the file. By default, the system assumes a sample rate of 1, so in time, each sample is plotted versus the sample number. To set a true time axis, set the sample rate (<b>-R</b> or <b>--sample-rate</b>) to the sample rate used when capturing the samples.</p> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>Input file with samples</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> {complex64,float32,uint32,int32,uint16,int16,uint8,int8}, <b>--data-type</b> {complex64,float32,uint32,int32,uint16,int16,uint8,int8}</dt> 
<dd>Specify the data type [default='complex64']</dd> 
<dt><b>-B</b> BLOCK, <b>--block</b> BLOCK</dt> 
<dd>Specify the block size [default=1000]</dd> 
<dt><b>-s</b> START, <b>--start</b> START</dt> 
<dd>Specify where to start in the file [default=0]</dd> 
<dt><b>-R</b> SAMPLE_RATE, <b>--sample-rate</b> SAMPLE_RATE</dt> 
<dd>Set the sampler rate of the data [default=1.0]</dd>
</dl> <h2>SEE ALSO</h2>
<p>gr_plot_char(1) gr_plot_const(1) gr_plot_fft_c(1) gr_plot_fft_f(1) gr_plot_float(1) gr_plot_int(1) gr_plot_iq(1) gr_plot_psd_c(1) gr_plot_psd_f(1) gr_plot_qt(1) gr_plot_short(1)</p>
