---
title: "upscale_cap(1)"
name: "upscale_cap"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_cap/"
description: "upscale_cap – Upscale capillary pressure and water saturation."
---

<p>upscale_cap – Upscale capillary pressure and water saturation.</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_cap [option value] [grid file] [rock file 1] [rock file 2] [rock file 3] ...</code></pre><h2>DESCRIPTION</h2>
<p>Upscale the capillary pressure function and water saturation, both for the whole geometry, and on a per rocktype basis.</p>
<p>Example usage:</p>
<p>upscale_cap grid.grdecl swof1.inc swof2.inc</p>
<p>For isotropic input, the rock file has four columns, and looks like this:</p>
<p>-- Stone 1 -- Sw Krw Kro J-func <br/> 1.42000E-01 0.00000E+00 1.00000E+00 2.25999E+00 <br/> 2.79250E-01 1.93652E-03 5.03619E-01 5.76122E-02 <br/> 4.14850E-01 1.09648E-02 2.36036E-01 -1.23421E-02 <br/> 6.14150E-01 4.10007E-02 3.95006E-02 -8.96693E-02 <br/> 7.26100E-01 1.41398E-01 9.30808E-03 -1.19849E-01 <br/> 9.48000E-01 8.40000E-01 0.00000E+00 -1.42553E+00</p>
 <h2>OPTIONS</h2>
<p><b>-points</b> Number of saturation points to upscale for, uniformly distributed. Defaults to 30. <br/> <b>-jFunctionCurve</b> If upscaleBothPhases is false and input is isotropic,the column number in the stone-files that represent the Leverett J-function. Defaults to 4. <br/> <b>-surfaceTension</b> Surface tension in dynes/cm to use in J-function/Pc conversion. Contact angle is not supported, and os heta=1 is effectively used. Defaults to 11. <br/> <b>-output</b> Filename for where to write upscaled values. <br/> <b>-maxPermContrast</b> Maximal permeability contrast in model. Defaults to 1e7. <br/> <b>-minPerm</b> Minimum value allowed for phase permeability. Defaults to 1e-12.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_relperm</p>
