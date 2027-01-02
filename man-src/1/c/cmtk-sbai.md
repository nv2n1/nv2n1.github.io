---
title: "cmtk-sbai(1)"
name: "cmtk-sbai"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-sbai/"
description: "sbai – Shape-Based Averaging and interpolation of label images"
---

<p>sbai – Shape-Based Averaging and interpolation of label images</p> <h2>SYNOPSIS</h2>
<pre><code>sbai InputImageVector</code></pre><h2>DESCRIPTION</h2>
<p>Average segmentations (label fields) using the Euclidean Distance Transform. This tool performs joint interpolation and averaging by interpolating from the EDT. This requires that the inputs are transformations from the same fixed to (not necessarily) different moving images. EDT computation is done in the space of each moving image. See http://dx.doi.org/10.1109/TIP.2006.884936 for details of the underlying algorithm.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--num-labels</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of labels. It is assumed that only values [0..num] occur in the images <b>[Default: 0]</b></dd> 
<dt><b>--padding</b> <i>&lt;float&gt;</i>, <b>-p</b> <i>&lt;float&gt;</i></dt> 
<dd>Padding value in input image <b>[Default: disabled]</b></dd> 
<dt><b>--replace-from</b> <i>&lt;string&gt;</i></dt> 
<dd>Replace from pattern</dd> 
<dt><b>--replace-to</b> <i>&lt;string&gt;</i></dt> 
<dd>Replace to pattern</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>File name for output segmentation file. <b>[Default: sbai.nii ]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
