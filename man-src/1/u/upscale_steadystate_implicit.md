---
title: "upscale_steadystate_implicit(1)"
name: "upscale_steadystate_implicit"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_steadystate_implicit/"
description: "upscale_steadystate_implicit – Upscale two-phase relative permeability"
---

<p>upscale_steadystate_implicit – Upscale two-phase relative permeability</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_steadystate_implicit [option=value] [option=value] ...</code></pre><h2>DESCRIPTION</h2>
<p>Upscale two-phase relative permeability for different saturations and pressure gradients. For each saturation point, the model is initialized with capillary equilibrium. Then for each pressure drop points, the transport solver is run until steady state is reached and relative permeabilities are computed from the phase mobilities.</p>
<p>Example usage:</p>
<p>upscale_steadystate_implicit fileformat=eclipse filename=grid.grdecl rock_list=rocklist.txt boudary_condition_type=0</p> <h2>OPTIONS</h2>
<p><b>fileformat</b> Grid format, eclipse or cartiesian. Defaults to cartesian. <br/> <b>filename</b> Grid filename. <br/> <b>rock_list</b> A file with a list of one file name per satnum specifying two phase properties for each rock type. <br/> <b>boundary_condition_type</b> Boundary condition type.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_relperm</p>
