---
title: "fits2bitmap(1)"
name: "fits2bitmap"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fits2bitmap/"
description: "fits2bitmap – Create a bitmap file from a FITS image."
---

<p>fits2bitmap – Create a bitmap file from a FITS image.</p> <h2>DESCRIPTION</h2>
<p>usage: fits2bitmap [-h] [-e hdu] [-o filename] [--scale SCALE] [--power POWER]</p>
<dl> 
 
<dd>[--asinh_a ASINH_A] [--min_cut MIN_CUT] [--max_cut MAX_CUT] [--min_percent MIN_PERCENT] [--max_percent MAX_PERCENT] [--percent PERCENT] [--cmap colormap_name] filename [filename ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Path to one or more FITS files to convert</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-e</b> hdu, <b>--ext</b> hdu</dt> 
<dd>specify the HDU extension number or name</dd> 
<dt><b>-o</b> filename</dt> 
<dd>Filename for the output image (Default is a PNG file with the same name as the FITS file)</dd> 
<dt><b>--scale</b> SCALE</dt> 
<dd>Type of image scaling (&quot;linear&quot;, &quot;sqrt&quot;, &quot;power&quot;, &quot;log&quot;, or &quot;asinh&quot;)</dd> 
<dt><b>--power</b> POWER</dt> 
<dd>Power index for &quot;power&quot; scaling</dd> 
<dt><b>--asinh_a</b> ASINH_A</dt> 
<dd>The value in normalized image where the asinh curve transitions from linear to logarithmic behavior (used only for &quot;asinh&quot; scaling)</dd> 
<dt><b>--min_cut</b> MIN_CUT</dt> 
<dd>The pixel value of the minimum cut level</dd> 
<dt><b>--max_cut</b> MAX_CUT</dt> 
<dd>The pixel value of the maximum cut level</dd> 
<dt><b>--min_percent</b> MIN_PERCENT</dt> 
<dd>The percentile value used to determine the minimum cut level</dd> 
<dt><b>--max_percent</b> MAX_PERCENT</dt> 
<dd>The percentile value used to determine the maximum cut level</dd> 
<dt><b>--percent</b> PERCENT</dt> 
<dd>The percentage of the image values used to determine the pixel values of the minimum and maximum cut levels</dd> 
<dt><b>--cmap</b> colormap_name</dt> 
<dd>matplotlib color map name</dd>
</dl>
