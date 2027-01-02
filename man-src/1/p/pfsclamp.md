---
title: "pfsclamp(1)"
name: "pfsclamp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsclamp/"
description: "pfsclamp – Clamp color and luminance channel values to be within the specified range"
---

<p>pfsclamp – Clamp color and luminance channel values to be within the specified range</p> <h2>SYNOPSIS</h2>
<pre><code>pfsclamp [--min &lt;minimum&gt;] [--max &lt;maximum&gt;] [--percentile] [--zero] [--rgb]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to clamp values of luminance and color channels to be within the specified range. I.e. if a value in the channel is above the specified maximum or below specified minimum, set the value to either minimum or maximum.</p>
<p>The command operates directly on XYZ channels.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--min &lt;val&gt;</dt> 
<dd> <p>Lower bound for clamping. Default value: 0.0001 (10^-4)</p>  </dd> 
<dt>--max &lt;val&gt;</dt> 
<dd> <p>Upper bound for clamping. Default value: 100000000 (10^8)</p>  </dd> 
<dt>--percentile, -p</dt> 
<dd> <p>Treat given min and max values as a percentile.</p>  </dd> 
<dt>--zero, -z</dt> 
<dd> <p>Set values out of clamping range to zero, instead of setting to specified maximum and minimum.</p>  </dd> 
<dt>--rgb</dt> 
<dd> <p>Perform clamping in RGB space.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsclamp | pfsout memorial_cl.hdr</dt> 
<dd> <p>Remove possible out-of-range values, for examples zeros, from memorial image.</p>  </dd> 
<dt>pfsin memorial.hdr | pfsclamp --max 0.95 -p | pfsout memorial_cl.hdr</dt> 
<dd> <p>Remove 5% of the brightest pixels from the original image.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt; and Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
