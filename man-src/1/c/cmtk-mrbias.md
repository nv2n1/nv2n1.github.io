---
title: "cmtk-mrbias(1)"
name: "cmtk-mrbias"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mrbias/"
description: "mrbias – MR Image Intensity Bias Field Correction"
---

<p>mrbias – MR Image Intensity Bias Field Correction</p> <h2>SYNOPSIS</h2>
<pre><code>mrbias InputImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>This program corrects intensity inhomogeneity artifacts in MR images using a bias field estimated via entropy minimization.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Bias Field Parameterization</h3>
<dl> 
<dt><b>--degree-add</b> <i>&lt;integer&gt;</i>, <b>-A</b> <i>&lt;integer&gt;</i></dt> 
<dd>Polynomial degree for additive correction. <b>[Default: 0]</b></dd> 
<dt><b>--degree-mul</b> <i>&lt;integer&gt;</i>, <b>-M</b> <i>&lt;integer&gt;</i></dt> 
<dd>Polynomial degree for multiplicative correction. <b>[Default: 2]</b></dd> 
<dt><b>--incremental</b>, <b>-I</b></dt> 
<dd>Incrementally increase polynomial degrees.</dd>
</dl> <h3>Input Image Preprocessing</h3>
<dl> 
<dt><b>--set-padding-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Set padding value for input intensity image. Pixels with this value will be ignored. <b>[Default: disabled]</b></dd> 
<dt><b>--mask</b> <i>&lt;labelmap-path&gt;</i>, <b>-m</b> <i>&lt;labelmap-path&gt;</i></dt> 
<dd>Binary mask image filename. <b>[Default: NONE]</b></dd> 
<dt><b>--thresh-min</b> <i>&lt;float&gt;</i>, <b>-t</b> <i>&lt;float&gt;</i></dt> 
<dd>Minimum intensity threshold for image foreground. <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-max</b> <i>&lt;float&gt;</i>, <b>-T</b> <i>&lt;float&gt;</i></dt> 
<dd>Minimum intensity threshold for image foreground. <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-auto</b></dt> 
<dd>Automatic minimum intensity threshold selection for image foreground using an estimate of image noise level.</dd> 
<dt><b>--thresh-otsu-nbins</b> <i>&lt;integer&gt;</i></dt> 
<dd>If this is a positive integer, use automatic minimum intensity threshold selection for image foreground by Otsu thresholding with given number of histogram bins. <b>[Default: 0]</b></dd>
</dl> <h3>Entropy Estimation Settings</h3>
<dl> 
<dt><b>--log-intensities</b>, <b>-L</b></dt> 
<dd>Use log intensities for entropy estimation.</dd> 
<dt><b>--sampling-density</b> <i>&lt;float&gt;</i>, <b>-s</b> <i>&lt;float&gt;</i></dt> 
<dd>Image sampling density to use only subset of image pixels <b>[Default: disabled]</b></dd> 
<dt><b>--num-bins</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of histogram bins for entropy estimation <b>[Default: 256]</b></dd>
</dl> <h3>Optimization Algorithm Settings</h3>
<dl> 
<dt><b>--step-max</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum (initial) search step size. <b>[Default: 1]</b></dd> 
<dt><b>--step-min</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum (final) search step size. <b>[Default: 0.1]</b></dd>
</dl> <h3>Input and Output Options</h3>
<dl> 
<dt><b>--import-bias-add</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Import additive bias field (disables optimization). <b>[Default: NONE]</b></dd> 
<dt><b>--import-bias-mul</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Import multiplicative bias field (disables optimization). <b>[Default: NONE]</b></dd> 
<dt><b>--write-bias-add</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for output of additive bias field. <b>[Default: NONE]</b></dd> 
<dt><b>--write-bias-mul</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for output of multiplicative bias field. <b>[Default: NONE]</b></dd> 
<dt><b>--write-float</b>, <b>-F</b></dt> 
<dd>Write output image with floating point pixel data. If this is not given, the input data type is used.</dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly created image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
