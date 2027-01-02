---
title: "cmtk-gregxform(1)"
name: "cmtk-gregxform"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-gregxform/"
description: "gregxform – Apply coordinate transformations to lists of point coordinates"
---

<p>gregxform – Apply coordinate transformations to lists of point coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>gregxform [options] transformation</code></pre><h2>DESCRIPTION</h2>
<p>THIS TOOL IS DEPRECATED. PLEASE USE streamxform INSTEAD.</p>
<p>This tool reads a list of 3D coordinates and applies a coordimnate transformation to them. The transformation can optionally be inverted. The transformed coordinates are then written to standard output.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--accuracy</b> <i>&lt;double&gt;</i>, <b>-a</b> <i>&lt;double&gt;</i></dt> 
<dd>Approximation accuracy (maximum error) <b>[Default: 0.01]</b></dd> 
<dt><b>--no-check</b>, <b>-x</b></dt> 
<dd>Disable accuracy checking and always output something</dd> 
<dt><b>--forward</b>, <b>-f</b></dt> 
<dd>Apply forward transformation (default: backward)</dd> 
<dt><b>--fallback-inverse</b> <i>&lt;string&gt;</i>, <b>-F</b> <i>&lt;string&gt;</i></dt> 
<dd>Fallback inverse transformation (used for initialization and in case of failure) <b>[Default: NONE]</b></dd> 
<dt><b>--input-file</b> <i>&lt;string&gt;</i>, <b>-i</b> <i>&lt;string&gt;</i></dt> 
<dd>Input path [default: STDIN]. <b>[Default: NONE]</b></dd> 
<dt><b>--output-file</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path [default: STDOUT]. <b>[Default: NONE]</b></dd> 
<dt><b>--affine</b>, <b>-n</b></dt> 
<dd>Apply affine transformation even if warp studylist specified</dd> 
<dt><b>--binary</b>, <b>-b</b></dt> 
<dd>Read Binary input and produce binary output (floats)</dd> 
<dt><b>--jacobian</b>, <b>-j</b></dt> 
<dd>Calculate jacobian determinant rather than mapping point (default: false)					 	NB: JDet is &gt;1 if the sample volume is larger than the reference</dd> 
<dt><b>--normalised-jacobian</b>, <b>-J</b></dt> 
<dd>Calculate jacobian determinant normalised by global scaling factor (default: false)</dd> 
<dt><b>--return-global-scaling</b>, <b>-g</b></dt> 
<dd>Return global scaling factor ie the scaling due to initial affine</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
