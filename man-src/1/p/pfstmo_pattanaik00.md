---
title: "pfstmo_pattanaik00(1)"
name: "pfstmo_pattanaik00"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_pattanaik00/"
description: "pfstmo_pattanaik00 – Time-dependent Visual Adaptation Model"
---

<p>pfstmo_pattanaik00 – Time-dependent Visual Adaptation Model</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_pattanaik00 [--time-dependence] [--fps &lt;val&gt;] [--mul &lt;multiplier&gt;] [--local] [--cone &lt;val&gt;] [--rod &lt;val&gt;] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements a tone mapping operator as described in:</p>
<p>Time-Dependent Visual Adaptation for Realistic Image Display. S.N. Pattanaik, J. Tumblin, H. Yee, and D.P. Greenberg. In Proceedings of ACM SIGGRAPH 2000.</p>
<p>This operator requires properly calibrated image data (in cd/m2) and its results should be gamma corrected.</p>
<p>The local version of this operator is based on the following paper:</p>
<p>Adaptive Gain Control For High Dynamic Range Image Display. S.N. Pattanaik, H. Yee. In proceedings of SCCG 2002.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--time-dependence, -t</dt> 
<dd> <p>Use time dependent model of adaptation. This should be used for tone mapping of an animation. It has no influence on single-frame input. Switched off by default. Note: it is important to correctly set the speed of the input animation (--fps).</p> </dd> 
<dt>--fps &lt;val&gt;, -f &lt;val&gt;</dt> 
<dd> <p>Speed of input animation in frames per second. Used when time-dependence is switched on (-t). Default value: 16.0</p> </dd> 
<dt>--mul &lt;multiplier&gt;, -m &lt;multiplier&gt;</dt> 
<dd> <p>Multiply input values by a multiplier value. Useful if input data is not calibrated. Default value: 1.0</p> </dd> 
<dt>--local, -l</dt> 
<dd> <p>Use local version of the tone mapping. Time-dependent effects are cancelled while using local version, global version is used by default.</p> </dd> 
<dt>--cone &lt;val&gt;, -c &lt;val&gt;</dt> 
<dd> <p>Set the adaptation level for cones. If --rod parameter is not used, this will also set the adaptation level for rods. By default, the adaptation level is calculated as a logarithmic average of luminance in the input image.</p> </dd> 
<dt>--rod &lt;val&gt;, -r &lt;val&gt;</dt> 
<dd> <p>Set the adaptation level for rods. By default, the adaptation level is calculated as a logarithmic average of luminance in the input image.</p> </dd> 
<dt>--verbose</dt> 
<dd> <p>Print additional information during program execution.</p> </dd> 
<dt>--help</dt> 
<dd> <p>Print list of command line options.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_pattanaik00 -m 650 | pfsgamma -g 2.2 | pfsout memorial.png</dt> 
<dd>Tone map image, apply gamma correction, and save it in png format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
