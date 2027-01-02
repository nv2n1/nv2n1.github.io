---
title: "cmtk-gmm(1)"
name: "cmtk-gmm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-gmm/"
description: "gmm – Gaussian mixture model segmentation"
---

<p>gmm – Gaussian mixture model segmentation</p> <h2>SYNOPSIS</h2>
<pre><code>gmm InputImage OutputImage PriorImages</code></pre><h2>DESCRIPTION</h2>
<p>Segment an image into c classes using the EM algorithm for Gaussian mixtures with optional priors.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--xml</b></dt> 
<dd>Write command line syntax specification in XML markup (for Slicer integration).</dd> 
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
</dl> <h3>General Classification Parameters</h3>
<dl> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to foreground mask image. If this is not provided, the input image is used as its own mask, but this does not work properly if the input image itself has pixels with zero or negative values. <b>[Default: NONE]</b></dd> 
<dt><b>--classes</b> <i>&lt;integer&gt;</i>, <b>-c</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of classes. <b>[Default: 3]</b></dd> 
<dt><b>--iterations</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of EM iterations. <b>[Default: 10]</b></dd>
</dl> <h3>Handling of Priors</h3>
<dl> 
<dt><b>--priors-init-only</b></dt> 
<dd>Use priors for initialization only.</dd> 
<dt><b>--prior-epsilon</b> <i>&lt;double&gt;</i>, <b>-e</b> <i>&lt;double&gt;</i></dt> 
<dd>Small value to add to all class priors to eliminate zero priors. <b>[Default: 0]</b></dd>
</dl> <h3>Output Parameters</h3>
<dl> 
<dt><b>--probability-maps</b>, <b>-p</b></dt> 
<dd>Write probability maps. The file names for these maps will be generated from the output image path by inserting '_prob#' before the file format suffix, where '#' is the index of the respective class, numbered starting at 1 (zero is background).</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
