---
title: "cmtk-xform2dfield(1)"
name: "cmtk-xform2dfield"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-xform2dfield/"
description: "xform2dfield – Transformation to Deformation Field"
---

<p>xform2dfield – Transformation to Deformation Field</p> <h2>SYNOPSIS</h2>
<pre><code>xform2dfield OutputPath ReferenceImage XformList</code></pre><h2>DESCRIPTION</h2>
<p>Convert parametric rigid or nonrigid transformation to deformation field, sampled at pixel locations of a given reference image</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Main Options</h3>
<dl> 
<dt><b>--mask</b>, <b>-m</b></dt> 
<dd>Use reference image pixels as a binary mask.</dd> 
<dt><b>--target-image-fsl</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to optional target image to be used in FSL. This is the image that the transformation (and thus the created deformation field) maps to. When creating a deformation field to be used with FSL's &quot;applywarp&quot; tool, is may be necessary to determine whether the x coordinate of the resulting deformation vectors has to be flipped. <b>[Default: disabled]</b></dd> 
<dt><b>--inversion-tolerance-factor</b> <i>&lt;double&gt;</i></dt> 
<dd>Factor for numerical tolerance of B-spline inversion [multiples of minimum grid pixel size; default=0.1] <b>[Default: 0.1]</b></dd> 
<dt><b>--downsample</b> <i>&lt;string&gt;</i></dt> 
<dd>Downsample grid by factors 'x,y,z' or by single factor 'xyz' <b>[Default: NONE]</b></dd> 
<dt><b>--output-absolute</b></dt> 
<dd>Make output deformation field with absolute target location vectors, rather than relative offset vectors.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
