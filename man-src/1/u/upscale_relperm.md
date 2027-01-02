---
title: "upscale_relperm(1)"
name: "upscale_relperm"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_relperm/"
description: "upscale_relperm – Upscale two-phase relative permeability"
---

<p>upscale_relperm – Upscale two-phase relative permeability</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_relperm [option=value] [grid file] [rock file 1] [rock file 2] [rock file 3] ...</code></pre><h2>DESCRIPTION</h2>
<p>Upscale two-phase relative permeability in the capillary limit for lithofacies models described by Eclipse corner point grids.</p>
<p>Example usage:</p>
<p>upscale_relperm -bc p grid.grdecl swof1.inc swof2.inc</p>
<p>For isotropic input, the rock file has four columns, and looks like this:</p>
<p>-- Stone 1 -- Sw Krw Kro J-func <br/> 1.42000E-01 0.00000E+00 1.00000E+00 2.25999E+00 <br/> 2.79250E-01 1.93652E-03 5.03619E-01 5.76122E-02 <br/> 4.14850E-01 1.09648E-02 2.36036E-01 -1.23421E-02 <br/> 6.14150E-01 4.10007E-02 3.95006E-02 -8.96693E-02 <br/> 7.26100E-01 1.41398E-01 9.30808E-03 -1.19849E-01 <br/> 9.48000E-01 8.40000E-01 0.00000E+00 -1.42553E+00</p>
 <h2>OPTIONS</h2>
<p><b>-bc</b> Which boundary conditions to use. Possible values are p (periodic), f (fixed) or l (linear). Defaults to f. <br/> <b>-points</b> Number of saturation points to upscale for, uniformly distributed. Defaults to 30. <br/> <b>-upscaleBothPhases</b> Whether to upscale both phases or not. Defaults to true. <br/> <b>-relPermCurve</b> If upscaleBothPhases is false and input is isotropic, this specifies the column number in the rock-files to be upscaled. Defaults to 2. <br/> <b>-jFunctionCurve</b> If upscaleBothPhases is false and input is isotropic,the column number in the stone-files that represent the Leverett J-function. Defaults to 4. <br/> <b>-gravity</b> Gravitational acceleration, in m/s². Use 9.8 for standard gravity. Defaults to 0. <br/> <b>-fluids</b> Which two-phase fluid system we are dealing with. Possible values are ow (oil/water) and go (gas/oil). Defaults to ow. <br/> <b>-surfaceTension</b> Surface tension in dynes/cm to use in J-function/Pc conversion. Contact angle is not supported, and os heta=1 is effectively used. Defaults to 11. <br/> <b>-waterDensity</b> Density of water, in g/cm³. Only relevant for non-zero gravity. If fluids is set to go (gas/oil), this should be set to density of gas. Defaults to 1.0. <br/> <b>-oilDensity</b> Density of oil, in g/cm³. Only relevant for non-zero gravity. Defaults to 0.6. <br/> <b>-output</b> Filename for where to write upscaled values. <br/> <b>-doEclipseCheck</b> Check that input curves includes critical saturation points, i.e. saturation points where relperms are 0. See critRelpermThresh. Defaults to true. <br/> <b>-critRelpermThresh</b> If minimum relperm value is less than this value, it is set to 0. Only applicable if doEclipseCheck is true. Defaults to 1e-6. <br/> <b>-interpolate</b> If this option is used, the outputted values will be interpolated values using the supplied number of points (integer larger than 0). Monotone cubic interpolation is used, and will thus produce a smooth curve for a few number of saturation points.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_perm</p>
