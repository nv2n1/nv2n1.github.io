---
title: "upscale_cond(1)"
name: "upscale_cond"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_cond/"
description: "upscale_cond – Upscale electrical resistivity/conductivity"
---

<p>upscale_cond – Upscale electrical resistivity/conductivity</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_cond [option value] [grid file] [J-function file 1] [J-function file 2] [J-function file 3] ...</code></pre><h2>DESCRIPTION</h2>
<p>Reads in a lithofacies geometry in Eclipse format, reads in J(S_w) for each rock type, and calculates upscaled resistivity values for values of water saturation.</p>
<p>Example usage:</p>
<p>upscale_cond -bc p grid.grdecl Jfunc1.datan Jfunc2.data</p>
 <h2>OPTIONS</h2>
<p><b>-bc</b> Which boundary conditions to use. Possible values are p (periodic), f (fixed) or l (linear). Defaults to f. <br/> <b>-points</b> Number of saturation points to upscale for, uniformly distributed. Defaults to 30. <br/> <b>-resistivityCutoff</b> Cut-off value for resistivity. Defaults to 10000. <br/> <b>-lithologyCoeff</b> Archie parameter. Defaults to 1.0. <br/> <b>-cementationExponent</b> Archie parameter. Defaults to 1.8. <br/> <b>-saturationExponent</b> Archie parameter. Defaults to 2.3. <br/> <b>-waterresistivity</b> Resistivity of formation water. <br/> <b>-mudresistivity</b> Resistivity of mud. Defaults to 1.4. <br/> <b>-mud1rocktype</b> First mud rock type, 0 if there are no mud types. Defaults to 0. <br/> <b>-mud2rocktype</b> Second mud rock type. Defaults to 0. <br/> <b>-jFunctionCurve</b> Which column in the supplied J-files corresponds to the J-function values. Defaults to 2. <br/> <b>-surfaceTension</b> Surface tension in dynes/cm to use in J-function/Pc conversion. Defaults to 11. <br/> <b>-output</b> Filename for where to write upscaled values. <br/> <b>-interpolate</b> If supplied and &gt; 1, the output will be interpolated using monotone cubic interpolation on a uniform grid with the specified number of points. Suggested value: 1000. <br/> <b>-rock&lt;int&gt;cemexp &lt;float&gt;</b> Cementation exponent can be set on a per rocktype basis. <br/> <b>-rock&lt;int&gt;satexp &lt;float&gt;</b> Saturation exponent can be set on a per rocktype basis.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_perm</p>
