---
title: "cmtk-geomatch(1)"
name: "cmtk-geomatch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-geomatch/"
description: "geomatch – Check whether the geometries (e.g., grid dimensions, pixel sizes, spatial coordinates) or two or more images match."
---

<p>geomatch – Check whether the geometries (e.g., grid dimensions, pixel sizes, spatial coordinates) or two or more images match.</p> <h2>SYNOPSIS</h2>
<pre><code>geomatch ImagePaths</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads two or more images and tests whether their grid dimensions, pixel sizes, and image-to-space transformations match. Optionally, all images are reoriented into standard orientation before performing the test. If all images match, the tool returns with exit code 0, otherwise it returns with exit code 2. In case of an error (e.g., one of the images can not be read), the exit code is 1.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--read-ras</b></dt> 
<dd>Read all images in RAS orientation</dd>
</dl> <h3>Image Comparison Options</h3>
<dl> 
<dt><b>--no-check-xforms</b></dt> 
<dd>Do not check transformation matrices.</dd> 
<dt><b>--no-check-pixels</b></dt> 
<dd>Do not check pixelsizes.</dd> 
<dt><b>--tolerance</b> <i>&lt;double&gt;</i></dt> 
<dd>Numerical tolerance for floating point comparisons of transformation matrices. <b>[Default: 1e-06]</b></dd> 
<dt><b>--tolerance-xlate</b> <i>&lt;double&gt;</i></dt> 
<dd>Numerical tolerance for floating point comparisons of the translational components of the transformation matrices. <b>[Default: 0.001]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
