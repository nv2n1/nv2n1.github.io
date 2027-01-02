---
title: "cmtk-fit_affine_xform(1)"
name: "cmtk-fit_affine_xform"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-fit_affine_xform/"
description: "fit_affine_xform – Fit Single Affine Transformation to Concatenated List"
---

<p>fit_affine_xform – Fit Single Affine Transformation to Concatenated List</p> <h2>SYNOPSIS</h2>
<pre><code>fit_affine_xform InputImage XformList</code></pre><h2>DESCRIPTION</h2>
<p>Fit a linear affine transformation to a list of concatenated, optionally inverted, transformations.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--inversion-tolerance</b> <i>&lt;double&gt;</i></dt> 
<dd>Numerical tolerance of B-spline inversion in mm. Smaller values will lead to more accurate inversion, but may increase failure rate. <b>[Default: 1e-08]</b></dd>
</dl> <h3>Fitting Options</h3>
<dl> 
<dt><b>--rigid</b></dt> 
<dd>Fit rigid transformation (rotation and translation only) using SVD.</dd> 
<dt><b>--affine</b></dt> 
<dd>Fit full affine transformation (rotation, translation, scales, shears) using pseudoinverse. <b>[This is the default]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;transformation-path&gt;</i>, <b>-o</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Path for the output transformation. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
