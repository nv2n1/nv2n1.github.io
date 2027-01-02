---
title: "cpchop_depthtrend(1)"
name: "cpchop_depthtrend"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpchop_depthtrend/"
description: "cpchop_depthtrend – Upscale simple statistics"
---

<p>cpchop_depthtrend – Upscale simple statistics</p> <h2>SYNOPSIS</h2>
<pre><code>cpchop_depthtrend gridfilename=cornerpointgrid.grdecl [option=value]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a variant of cpchop. Instead of subsampling randomly, it picks subsamples downwards in a model. It is specifically designed for extracting laterally extensive subsamples in specified intervals downwards through a model, in order to analyze depth trends in porosity in particular.</p>
<p>Example usage:</p>
<p>cpchop_depthtrend gridfilename=cornerpointgrid.grdecl subsamples=100 ilen=5 jlen=5 zlen=5</p> <h2>OPTIONS</h2>
<p><b>zresolution</b> Vertical distance between subsamples. Defaults to 1. <br/> <b>subsamples</b> Number of subsamples. Defaults to 1. <br/> <b>filebase</b> If supplied, grdecl-files for each subsample will be written to files named using this filebase, it may include directory names. <br/> <b>resultfile</b> Name of a textfile to output table of results per subsample to. <br/> <b>ilen</b> Length in i-direction of subsample, specified in number of cells. Defaults to all cells in i-direction. <br/> <b>jlen</b> Length in j-direction of subsample, specified in number of cells. Defaults to all cells in j-direction. <br/> <b>zlen</b> Length in z-direction of subsample, specified in the grids length unit (typically cm or m). Defaults to full height. <br/> <b>imin</b> Can be used to limit the search area for random subsamples. Defaults to minimum i in inputgrid (full model). <br/> <b>imax</b> Can be used to limit the search area for random subsamples. Defaults to maximum i in inputgrid (full model). <br/> <b>jmin</b> Analog to imin, but in j-direction. Defaults to minimum j in inputgrid (full model). <br/> <b>jmax</b> Analog to imax, but in j-direction. Defaults to maximum j in inputgrid (full model). <br/> <b>zmin</b> Analog to imin, but in z-direction and specified in the grids length unit. Defaults to minimum in inputgrid. <br/> <b>zmax</b> Analog to imax, but in z-direction and specified in the grids length unit. Defaults to maximum in inputgrid. <br/> <b>upscale</b> Boolean for whether to do upscaling on the subsamples, either true or false. If the objective is to obtain a grdecl-file for the subsample, set to false for run time. Defaults to true. <br/> <b>bc</b> Boundary condition type for upscaling, either fixed or periodic. Defaults to fixed. <br/> <b>resettoorigin</b> If true, outputted grdecl-file will have its ZCORN-values and COORDS-values shifted so that the model is defined at the origin. If false, the outputted grdecl-file will be located in its original position. Defaults to true.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>cpchop</p>
