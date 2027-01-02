---
title: "cpregularize(1)"
name: "cpregularize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpregularize/"
description: "cpregularize – Program to regularize cornerpoint grids"
---

<p>cpregularize – Program to regularize cornerpoint grids</p> <h2>SYNOPSIS</h2>
<pre><code>cpregularize gridfilename=cornerpointgrid.grdecl [option=value]</code></pre><h2>DESCRIPTION</h2>
<p>Program to regularize cornerpoint grids. Caveats: - Only grids with vertical pillars - CornerPointChopper can only chop along existing pillars. In case your asked-for horizontal resolution does not divide the initial number of pillars in x/y, you will not obtain a fully regular grid, but still easier numerically. - Be careful with non-flat top and bottom boundary.</p>
<p>Example usage:</p>
<p>cpregularize gridfilename=grid.grdecl ires=5 jres=5 zres=5 resultgrid=regularizedgrid.grdecl</p> <h2>OPTIONS</h2>
<p><b>resultgrid</b> File name for regular grid. <br/> <b>ires</b> Resolution in i-direction. Defaults to 1. <br/> <b>jres</b> Resolution in j-direction. Defaults to 1. <br/> <b>zres</b> Resolution in z-direction. Defaults to 1. <br/> <b>imin</b> Can be used to limit the search area for random subsamples. Defaults to minimum i in inputgrid (full model). <br/> <b>imax</b> Can be used to limit the search area for random subsamples. Defaults to maximum i in inputgrid (full model). <br/> <b>jmin</b> Analog to imin, but in j-direction. Defaults to minimum j in inputgrid (full model). <br/> <b>jmax</b> Analog to imax, but in j-direction. Defaults to maximum j in inputgrid (full model). <br/> <b>zmin</b> Analog to imin, but in z-direction and specified in the grids length unit. Defaults to minimum in inputgrid. <br/> <b>zmax</b> Analog to imax, but in z-direction and specified in the grids length unit. Defaults to maximum in inputgrid. <br/> <b>minperm</b> Cut-off value for permeability.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_perm</p>
