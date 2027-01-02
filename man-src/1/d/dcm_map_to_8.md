---
title: "dcm_map_to_8(1)"
name: "dcm_map_to_8"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_map_to_8/"
description: "dcm_map_to_8 – map original pixel data (10, 12 bit) to 8 bit"
---

<p>dcm_map_to_8 – map original pixel data (10, 12 bit) to 8 bit 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_map_to_8 [-b] [-v] [-W width] [-C center] input output</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_map_to_8</i> reads one DICOM image (monochrome) and maps the pixel data to 8 bits. It does this by applying window width, window center, rescale slope, and rescale intercept values found in the information object. The user can override the window width and center values by supplying different values as command line arguments.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_map_to_8</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Read input file assuming the data is stored in big-endian byte order</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>-W width</b></dt> 
<dd>Override window width with this value</dd> 
<dt><b>-C center</b></dt> 
<dd>Override window center with this value</dd> 
<dt><b>input output</b></dt> 
<dd>Input and output files</dd>
</dl>
