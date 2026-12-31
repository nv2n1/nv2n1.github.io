---

title: "cvt(1)"
name: "cvt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvt/"
description: "cvt – calculate VESA CVT mode lines"
---

<p>cvt – calculate VESA CVT mode lines</p> <h2>SYNOPSIS</h2>
<pre><code>cvt [-v|--verbose] [-r|--reduced] h-resolution v-resolution [refresh]</code></pre><h2>DESCRIPTION</h2>
<p><i>Cvt</i> is a utility for calculating VESA Coordinated Video Timing modes. Given the desired horizontal and vertical resolutions, a modeline adhering to the CVT standard is printed. This modeline can be included in Xorg <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5)</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>refresh</b></dt> 
<dd>Provide a vertical refresh rate in Hz. The CVT standard prefers either 50.0, 60.0, 75.0 or 85.0Hz. The default is 60.0Hz.</dd> 
<dt><b>-v</b>|<b>--verbose</b></dt> 
<dd>Warn verbosely when a given mode does not completely correspond with CVT standards.</dd> 
<dt><b>-r</b>|<b>--reduced</b></dt> 
<dd>Create a mode with reduced blanking. This allows for higher frequency signals, with a lower or equal dotclock. Not for Cathode Ray Tube based displays though.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-gtf/">gtf</a>(1)</p> <h2>AUTHOR</h2>
<p>Luc Verhaegen.</p>
<p>This program is based on the Coordinated Video Timing sample implementation written by Graham Loveridge. This file is publicly available at &lt;http://www.vesa.org/Public/CVT/CVTd6r1.xls&gt;. CVT is a VESA trademark.</p>
