---
title: "pfsabsolute(1)"
name: "pfsabsolute"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsabsolute/"
description: "pfsabsolute – Convert luminance in images to absolute measure"
---

<p>pfsabsolute – Convert luminance in images to absolute measure</p> <h2>SYNOPSIS</h2>
<pre><code>pfsabsolute &lt;dest Y&gt; [&lt;src Y&gt;] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>pfsabsolute</b> applies all necessary operations to convert an image from relative luminance (tag LUMINANCE is RELATIVE) or display-dependent luma (tag LUMINANCE is DISPLAY) to absolute luminance values. When the luminance in an image is absolute (tag LUMINANCE set to ABSOLUTE), the Y channel represents physical luminance in cd/m^2. Absolute luminance levels are useful for some tone mapping algorithms and also for image or video compression.</p>
<p>The argument <b>&lt;dest Y&gt;</b> denotes the level of luminance that relative luminance <b>&lt;src Y&gt;</b> should be rescaled to. The luminance is in fact multiplied by the ratio &lt;dst Y&gt;/&lt;src Y&gt;. <b>&lt;src Y&gt;</b> is normally relative luminance checked with pfsview in the spot where the absolute luminance <b>&lt;dest Y&gt;</b> is measured, known or guessed. If <b>&lt;src Y&gt;</b> is omitted, the value 1 is assumed, so <b>&lt;dest Y&gt;</b> is just a scaling factor.</p>
<p>In case if display-depended luma (tag LUMINANCE is DISPLAY), the inverse gamma correction is applied (assuming sRGB color space). In such case <b>&lt;dest Y&gt;</b> is usually the maximum luminance of a display (e.g. 80 cd/m^2).</p>
<p>This command always sets LUMINANCE tag to ABSOLUTE.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsabsolute 20 0.04 | pfsview</dt> 
<dd> <p>Multiply luminance in memorial image, so that relative luminance 0.04 becomes 20 cd/m^2. Normally, the value 0.04 is check using pfsview in the spot, where the absolute luminance (which equals in this case 20 cd/m^2) is known.</p>  </dd> 
<dt>pfsin lena.png | pfsabsolute 80 | pfsview</dt> 
<dd> <p>Convert lena image from sRGB color space to absolute XYZ, assuming maximum luminance of the monitor 80 cd/m^2.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsinppm</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>
