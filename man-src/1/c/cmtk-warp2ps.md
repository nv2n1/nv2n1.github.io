---
title: "cmtk-warp2ps(1)"
name: "cmtk-warp2ps"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-warp2ps/"
description: "warp2ps – Deformation to PostScript"
---

<p>warp2ps – Deformation to PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>warp2ps [options] referenceImage xform</code></pre><h2>DESCRIPTION</h2>
<p>Write deformation field as deformed grid in PostScript format for visualization and illustration</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--invert-xform</b></dt> 
<dd>Invert the main transformation</dd> 
<dt><b>--minus-xform</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Subtract this transformation (e.g., to exclude initial affine component) <b>[Default: NONE]</b></dd> 
<dt><b>--invert-minus-xform</b></dt> 
<dd>Invert the minus transformation</dd> 
<dt><b>--axis-z</b>, <b>-Z</b></dt> 
<dd>Slice orthogonal to z-axis (axial, default) <b>[This is the default]</b></dd> 
<dt><b>--axis-y</b>, <b>-Y</b></dt> 
<dd>Slice orthogonal to y-axis (sagittal)</dd> 
<dt><b>--axis-x</b>, <b>-X</b></dt> 
<dd>Slice orthogonal to x-axis (coronal)</dd> 
<dt><b>--slice</b> <i>&lt;integer&gt;</i></dt> 
<dd>Index of z-slice (default: center ) <b>[Default: -1]</b></dd> 
<dt><b>--line-width</b> <i>&lt;float&gt;</i></dt> 
<dd>Line width [default: 0] <b>[Default: 0]</b></dd> 
<dt><b>--sampling</b> <i>&lt;integer&gt;</i></dt> 
<dd>Sampling factor (default: 1) <b>[Default: 1]</b></dd> 
<dt><b>--scale</b> <i>&lt;float&gt;</i></dt> 
<dd>Coordinage scale factor (default: 1.0) <b>[Default: 1]</b></dd> 
<dt><b>--box</b>, <b>-b</b></dt> 
<dd>Draw reference bounding box</dd> 
<dt><b>--crop</b> <i>&lt;string&gt;</i>, <b>-C</b> <i>&lt;string&gt;</i></dt> 
<dd>Set in-plane crop region as 'x0,y0:x1,y1'</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
