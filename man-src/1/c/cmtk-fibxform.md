---
title: "cmtk-fibxform(1)"
name: "cmtk-fibxform"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-fibxform/"
description: "fibxform – Apply coordinate transformations to point coordinates in .fib file."
---

<p>fibxform – Apply coordinate transformations to point coordinates in .fib file.</p> <h2>SYNOPSIS</h2>
<pre><code>fibxform XformList</code></pre><h2>DESCRIPTION</h2>
<p>A file with fiber tracking results from the UNC Fiber Tracking tool is read from Standard Input and one or more (concatenated) coordinate transformations are applied to all fiber point coordinates. The result is written to Standard Output, again in UNC fiber file format.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--inversion-tolerance</b> <i>&lt;double&gt;</i></dt> 
<dd>Numerical tolerance of B-spline inversion in mm. Smaller values will lead to more accurate inversion, but may increase failure rate. <b>[Default: 0.001]</b></dd> 
<dt><b>--source-image</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Set source image of the transformation (i.e., an image defining the space in which fiber tracking was performed) to correct for differences in orientation and coordinate space. <b>[Default: NONE]</b></dd> 
<dt><b>--target-image</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Set target image of the transformation (i.e., the image that the fiber track points are mapped into) to correct for differences in orientation and coordinate space. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
