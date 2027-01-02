---
title: "mincmorph(1)"
name: "mincmorph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincmorph/"
description: "mincmorph – MNI medical image format tools"
---

<p>mincmorph – MNI medical image format tools</p> <h2>SYNOPSIS</h2>
<pre><code>mincmorph [options] &lt;in.mnc&gt; &lt;out.mnc&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Command-specific options: General options:</p>
<dl> 
<dt><b>-verbose</b>:</dt> 
<dd>be verbose</dd> 
<dt><b>-clobber</b>:</dt> 
<dd>clobber existing files</dd>
</dl>
<p>Outfile Options</p>
<dl> 
<dt><b>-filetype</b>:</dt> 
<dd>Use data type of the input file.</dd> 
<dt><b>-byte</b>:</dt> 
<dd>Write out byte data.</dd> 
<dt><b>-short</b>:</dt> 
<dd>Write out short integer data. (Default)</dd> 
<dt><b>-int</b>:</dt> 
<dd>Write out long integer data.</dd> 
<dt><b>-float</b>:</dt> 
<dd>Write out single-precision data.</dd> 
<dt><b>-double</b>:</dt> 
<dd>Write out double-precision data.</dd> 
<dt><b>-signed</b>:</dt> 
<dd>Write signed integer data.</dd> 
<dt><b>-unsigned</b>:</dt> 
<dd>Write unsigned integer data.</dd>
</dl>
<p>Kernel Options</p>
<dl> 
<dt><b>-2D04</b>:</dt> 
<dd>Use a 2D 4-connectivity kernel.</dd> 
<dt><b>-2D08</b>:</dt> 
<dd>Use a 2D 8-connectivity kernel.</dd> 
<dt><b>-3D06</b>:</dt> 
<dd>Use a 3D 6-connectivity kernel. (default)</dd> 
<dt><b>-3D26</b>:</dt> 
<dd>Use a 3D 26-connectivity kernel.</dd> 
<dt><b>-kernel</b>:</dt> 
<dd>&lt;kernel.kern&gt; read in a custom kernel file</dd>
</dl>
<p>Morphology Options</p>
<dl> 
<dt><b>-floor</b>:</dt> 
<dd>lowwer value for binarising or clamping</dd>
<dd>Default value: <b>-1</b>.79769e+308</dd></dl>
<dl> 
<dt><b>-ceil</b>:</dt> 
<dd>upper value for binarising or clamping (incl)</dd>
<dd>Default value: 1.79769e+308</dd></dl>
<dl> 
<dt><b>-range</b>:</dt> 
<dd>range for binarising or clamping (incl)</dd>
<dd>Default value: <b>-1</b>.79769e+308 1.79769e+308</dd></dl>
<dl> 
<dt><b>-foreground</b>:</dt> 
<dd>foreground value</dd>
<dd>Default value: 1</dd></dl>
<dl> 
<dt><b>-background</b>:</dt> 
<dd>background value</dd>
<dd>Default value: 0</dd></dl> <h3>Single morphological operations:</h3>
<dl> 
<dt><b>-binarise</b>:</dt> 
<dd>binarise volume using the input range</dd> 
<dt><b>-clamp</b>:</dt> 
<dd>clamp volume using the input range</dd> 
<dt><b>-pad</b>:</dt> 
<dd>pad volume with respect to the current kernel (<b>-background</b> to specify value)</dd> 
<dt><b>-erosion</b>:</dt> 
<dd>do a single erosion</dd> 
<dt><b>-dilation</b>:</dt> 
<dd>do a single dilation</dd> 
<dt><b>-median_dilation</b>:</dt> 
<dd>do a single median dilation (note: this is not a median filter!)</dd> 
<dt><b>-open</b>:</dt> 
<dd>open: dilation(erosion(X))</dd> 
<dt><b>-close</b>:</dt> 
<dd>close: erosion(dilation(X))</dd> 
<dt><b>-lowpass</b>:</dt> 
<dd>lowpass filter: close(open(X))</dd> 
<dt><b>-highpass</b>:</dt> 
<dd>highpass filter: X - lowpass(X)</dd> 
<dt><b>-convolve</b>:</dt> 
<dd>convolve file with kernel</dd> 
<dt><b>-distance</b>:</dt> 
<dd>distance transform</dd> 
<dt><b>-group</b>:</dt> 
<dd>label groups in ascending order</dd>
</dl> <h3>Successive morphological operations:</h3>
<dl> 
<dt><b>-successive</b>:</dt> 
<dd>Successive operations (Maximum: 100)</dd>
<dd>B[floor:ceil:fg:bg] - binarise in the range, using foreground and background K[floor:ceil:bg] - clamp between the specified range. Set other voxels to 'bg' (default: 0) P[bg] - pad volume with respect to the current kernel using 'bg' (default: 0) E - erosion D - dilation M - median dilation O - open C - close L - lowpass filter H - highpass filter X - convolve F - distance transform (binary input only - not checked) G - Label the groups in the volume in ascending order R[TYPE|file.kern] - (2D04|2D08|3D06|3D26) or read in a kernel file W[file.mnc] - write out current results I[cmp.mnc] - local xcorr between current file and cmp.mnc Default: &quot;B&quot;</dd></dl> <h3>Generic options for all commands:</h3>
<dl> 
<dt><b>-help</b>:</dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b>:</dt> 
<dd>Print version number of program and exit</dd>
<dd>mincmorph <b>-help</b></dd></dl>
