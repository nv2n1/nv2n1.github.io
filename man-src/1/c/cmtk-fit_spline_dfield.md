---
title: "cmtk-fit_spline_dfield(1)"
name: "cmtk-fit_spline_dfield"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-fit_spline_dfield/"
description: "fit_spline_dfield – Deformation Field to Transformation"
---

<p>fit_spline_dfield – Deformation Field to Transformation</p> <h2>SYNOPSIS</h2>
<pre><code>fit_spline_dfield InputDField OutputXform</code></pre><h2>DESCRIPTION</h2>
<p>Fit a parametric nonrigid transformation (B-spline free-form deformation) to a deformation field</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--absolute</b></dt> 
<dd>Input is an absolute transformation field [x maps to input(x)] <b>[This is the default]</b></dd> 
<dt><b>--relative</b></dt> 
<dd>Input is relative deformation field, e.g., a gradient or force field [x maps to x+input(x)]</dd>
</dl> <h3>Fitting Options</h3>
<dl> 
<dt><b>--levels</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of levels in the multi-level B-spline approximation procedure. <b>[Default: 1]</b></dd> 
<dt><b>--fit-affine-first</b></dt> 
<dd>Fit affine transformation first, then initialize spline with it.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--final-cp-spacing</b> <i>&lt;double&gt;</i></dt> 
<dd>Final control point grid spacing of the output B-spline transformation. <b>[Default: 0]</b></dd> 
<dt><b>--final-cp-dims</b> <i>&lt;string&gt;</i></dt> 
<dd>Final control point grid dimensions (i.e., number of controlpoints) of the output B-spline transformation. To be provided as 'dimX,dimY,dimZ'. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
