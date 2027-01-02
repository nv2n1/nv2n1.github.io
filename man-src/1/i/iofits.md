---
title: "iofits(1)"
name: "iofits"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iofits/"
description: "iofits – FITS data format conversion (pixel depth)"
---

<p>iofits – FITS data format conversion (pixel depth)</p> <h2>SYNOPSIS</h2>
<pre><code>iofits [options] &lt;in_fits&gt; &lt;out_fits&gt; &lt;depth&gt;</code></pre><h2>DESCRIPTION</h2>
<p>iofits converts FITS files of any pixel depth to another pixel depth (bits per pixel). Depth is given as in the FITS norm :</p>
<dl> 
<dt>•</dt> 
<dd><i>8</i> bits per pixel, unsigned.</dd> 
<dt>•</dt> 
<dd><i>16</i> bits per pixel, signed</dd> 
<dt>•</dt> 
<dd><i>32</i> bits per pixel, signed</dd> 
<dt>•</dt> 
<dd><i>-32</i> IEEE floating point</dd> 
<dt>•</dt> 
<dd><i>-64</i> IEEE double precision floating point</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-M</b><i> megs</i></dt> 
<dd>Memory handling. To avoid saturate memory for huge cubes, this parameter specifies the maximum amount of memory to use before swapping data to disk. The amount is given in Megabytes. (1Meg = 1,048,576 Bytes) The process time is then considerably slowed down. Default value is 50 megs.</dd>
</dl> <h2>FILES</h2>
<p>Input/output files shall all comply with FITS format.</p>
<p>The original FITS header of the input FITS file is conserved along, except for the following keywords: NAXIS, NAXISn, BITPIX, BSCALE, BZERO, which are related to the newly created file.</p>
<p>HISTORY keywords are appended to the FITS header to indicate the eclipse process modifications, together with the command line which was used to generate the file.</p> <h2>SEE ALSO</h2>
<p><b>average, filt, deadpix</b></p> <h2>BUGS</h2>
<p>In general, decreasing the resolution in number of bits per pixel almost always means loss of precision. No rescaling is done on the data, use this command with care!</p>
