---
title: "cmtk-average_images(1)"
name: "cmtk-average_images"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-average_images/"
description: "average_images – Average images"
---

<p>average_images – Average images</p> <h2>SYNOPSIS</h2>
<pre><code>average_images [options] image0 ...</code></pre><h2>DESCRIPTION</h2>
<p>This tool computes pixelwiase average, variance, standard deviation, z-score, or entropy images from a list of user-provided intensity images.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--mode</b></dt> 
<dd>Mode of averaging operation Supported values: &quot;avg&quot;, &quot;var&quot;, &quot;stdev&quot;, &quot;zscore&quot;, &quot;entropy&quot;, where the default is &quot;avg&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--avg</b></dt> 
<dd>Compute average (i.e., mean) image <b>[This is the default]</b></dd> 
<dt><b>--var</b></dt> 
<dd>Compute variance image</dd> 
<dt><b>--stdev</b></dt> 
<dd>Compute standard deviation image</dd> 
<dt><b>--zscore</b></dt> 
<dd>Compute z-score image</dd> 
<dt><b>--entropy</b></dt> 
<dd>Compute pixel-by-pixel population entropy image</dd>
</dl> <h3>Data Preprocessing</h3>
<dl> 
<dt><b>--log</b>, <b>-l</b></dt> 
<dd>Apply log to input data</dd> 
<dt><b>--abs</b>, <b>-a</b></dt> 
<dd>Use absolute input values</dd> 
<dt><b>--normalize-mean-stdev</b>, <b>-n</b></dt> 
<dd>Normalize image intensities using means and standard deviations</dd> 
<dt><b>--set-padding-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Define padding value in input images <b>[Default: disabled]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--outfile-name</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output file name <b>[Default: average.nii ]</b></dd> 
<dt><b>--type</b></dt> 
<dd>Scalar data type of output image. Supported values: &quot;float&quot;, &quot;double&quot;, where the default is &quot;float&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--float</b></dt> 
<dd>Single-precision float. <b>[This is the default]</b></dd> 
<dt><b>--double</b></dt> 
<dd>Double-precision float.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
