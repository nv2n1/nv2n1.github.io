---
title: "pfsstat(1)"
name: "pfsstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsstat/"
description: "pfsstat – Show frame / image statistics"
---

<p>pfsstat – Show frame / image statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pfsstat</code></pre><h2>DESCRIPTION</h2>
<p>This command will show a short text statistic on each image in the pfs stream. In the statistics you can find:</p>
<dl> 
<dt><b>File</b> - name of the input file</dt> 
 
<dt><b>Width, Height</b> - image dimensions</dt> 
 
<dt><b>Minimum</b> - minimum luminance of an image(*), given in linear</dt> 
<dd>units (relative luminance in cd/m^2) and logarithmic units</dd> 
<dt><b>Maximum</b> - maximum luminance of an image(*)</dt> 
 
<dt><b>Average</b> - average luminance of an image(*)</dt> 
 
<dt><b>Mean</b> - mean luminance of an image(*)</dt> 

</dl>
<p>(*) Before min, max, average, median and dynamic range is computed, the following processing is performed on an image: 1) negative and zero values are replaced with the smallest positive value (to compute logarithms); 2) the image is low-pass filtered. The low-pass filtering removes few very dark or very bright pixels that can significantly influence estimation of the dynamic range. The percentile, instead of a low-pass filter, is sometimes used for the same purpose. However, a low-pass filter is preferred to the percentile in pfstools since, taking into account the processing that is happening in the human visual system, low-frequency band filter is more plausible.</p>
<p>Note: This command requires GNU Octave.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsstat</dt> 

</dl>
<p>Show statistics for the memorial image.</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>
