---
title: "pfssize(1)"
name: "pfssize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfssize/"
description: "pfssize – Resize frames"
---

<p>pfssize – Resize frames</p> <h2>SYNOPSIS</h2>
<pre><code>pfssize [--x &lt;new_width&gt;] [--y &lt;new_height&gt;] [--ratio &lt;scale_ratio&gt;] [--maxx &lt;max_width&gt;] [--maxy &lt;max_heigh&gt;] [--minx &lt;max_width&gt;] [--miny &lt;max_heigh&gt;] [--filter &lt;filter-name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Resize all frames and all channels in the stream. Note that resampling is done on each channel as it is - for color images resampling is usually done in linear (not gamma corrected) XYZ color space.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--x &lt;new_width&gt;, -x &lt;new_width&gt;</dt> 
<dd> <p>New x resolution in pixels.</p>  </dd> 
<dt>--y &lt;new_height&gt;, -y &lt;new_height&gt;</dt> 
<dd> <p>New y resolution in pixels.</p>  </dd> 
<dt>--ratio &lt;scale_ratio&gt;, -r &lt;scale_ratio&gt;</dt> 
<dd> <p>Resize both width and height using the given ratio. Ratio equal 1 is the original size, lower than 1 makes the frames smaller and greater than 1, enlarges the frames.</p>  </dd> 
<dt>--minx &lt;max_width&gt;, --miny &lt;max_heigh&gt;</dt> 
<dd> <p>Make sure that the resulting image has at least &lt;min_width&gt; width and/or &lt;min_height&gt; height. Cannot be used in combination with -x, -y and --ratio.</p>  </dd> 
<dt>--maxx &lt;max_width&gt;, --maxy &lt;max_heigh&gt;</dt> 
<dd> <p>Make sure that the resulting image has at most &lt;max_width&gt; width and/or &lt;max_height&gt; height. Cannot be used in combination with -x, -y and --ratio.</p>  </dd> 
<dt>--filter &lt;filter-name&gt;, -f &lt;filter-name&gt;</dt> 
<dd> <p>Use filter &lt;filter-name&gt; for upsampling (on downsampling, box filter is always used). Available filters:</p> <p><b>BOX</b> Box filter. This is the fastest filter, but it also causes visible aliasing artifacts.</p> <p><b>LINEAR</b> (default) Bi-linear filter.</p> <p><b>MITCHELL</b> Mitchell filter. From <i>Mitchell and Netravali, Reconstruction</i> <i>Filters in Computer Graphics,In Computer Graphics, vol. 22 (4)</i> <i>1988</i>. Since the filter contains negative parts, it may cause halo artifacts and it may result in negative values for HDR images.</p>   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfssize -r 0.25 | pfsout memorial_small.hdr</dt> 
<dd> <p>Lower the resolution of memorial.hdr four times.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>
