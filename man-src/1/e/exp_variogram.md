---
title: "exp_variogram(1)"
name: "exp_variogram"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exp_variogram/"
description: "exp_variogram – compute variogram for a cornerpoint grid with properties."
---

<p>exp_variogram – compute variogram for a cornerpoint grid with properties.</p> <h2>SYNOPSIS</h2>
<pre><code>exp_variogram gridfilename=cornerpointgrid.grdecl [option=value]</code></pre><h2>DESCRIPTION</h2>
<p>This program computes data for an experimental variogram from a cornerpoint geometry with properties. This works by choosing pairs of volumes chosen randomly, and comparing their distance with the difference in their properties (poro or perm). Direction for pairing is set from the command line.</p> <h2>OPTIONS</h2>
<p><b>ilen</b> Length in i-direction of subsample, specified in number of cells. Defaults to all cells in i-direction. <br/> <b>jlen</b> Length in j-direction of subsample, specified in number of cells. Defaults to all cells in j-direction. <br/> <b>zlen</b> Length in z-direction of subsample, specified in the grids length unit (typically cm or m). Defaults to full height. <br/> <b>imin</b> Can be used to limit the search area for random subsamples. Defaults to minimum i in inputgrid (full model). <br/> <b>imax</b> Can be used to limit the search area for random subsamples. Defaults to maximum i in inputgrid (full model). <br/> <b>jmin</b> Analog to imin, but in j-direction. Defaults to minimum j in inputgrid (full model). <br/> <b>jmax</b> Analog to imax, but in j-direction. Defaults to maximum j in inputgrid (full model). <br/> <b>zmin</b> Analog to imin, but in z-direction and specified in the grids length unit. Defaults to minimum in inputgrid. <br/> <b>zmax</b> Analog to imax, but in z-direction and specified in the grids length unit. Defaults to maximum in inputgrid. <br/> <b>pairs</b> Number of pairs. Defaults to 100.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p>
