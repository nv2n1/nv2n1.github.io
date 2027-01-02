---
title: "upscale_elasticity(1)"
name: "upscale_elasticity"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_elasticity/"
description: "upscale_elasticity – Upscale elastic parameters"
---

<p>upscale_elasticity – Upscale elastic parameters</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_elasticity [grid file] [option=value]</code></pre><h2>DESCRIPTION</h2>
<p>Utility that generalizes Backus upscaling to general geometry. Elastic moduli specified on a cell-basis on corner-point grids can be upscaled to an elasticity tensor with possibly 21 independent components. The code simulates the 6 load conditions (three normal and three shear forces applied to the geometry) necessary for determining the elastic properties.</p>
<p>Example usage:</p>
<p>upscale_elasticity gridfilename=filename.grdecl rock_list=rocklist.txt output=outfilename.txt</p> <h2>OPTIONS</h2>
<p><b>gridfilename</b> Filename for grid file. <br/> <b>vtufilename</b> Save results to vtu file for visual inspection. If not specified, vtu results are not saved. <br/> <b>rock_list</b> A file with a list of one file per satnum specifying elastic properties for each rock type. <br/> <b>output</b> Filename for which results are written in ASCII format. If not specified, output is not written to file. <br/> <b>method</b> The kind of boundary couplings to use, can be 'mpc' or 'mortar'. Defaults to 'mortar' (best for non-perfect periodic grids). <br/> <b>Emin</b> Minimum E (youngs) modulus. Used to avid numerical issues if contrasts in grid is too large. Defaults to 0. <br/> <b>ctol</b> Collapse tolerance in grid parsing. Defaults to 1e-6. <br/> <b>ltol</b> Tolerance in iterative linear solvers. Defaults to 1e-8. <br/> <b>linsolver_type</b> Type of solver for linear system. Possibilities are 'iterative' and 'direct' (LU factorization). Default is 'iterative'.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p>
