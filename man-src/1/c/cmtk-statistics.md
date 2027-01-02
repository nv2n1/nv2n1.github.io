---
title: "cmtk-statistics(1)"
name: "cmtk-statistics"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-statistics/"
description: "statistics – Image statistics"
---

<p>statistics – Image statistics</p> <h2>SYNOPSIS</h2>
<pre><code>statistics [options] ImageFile0 [ImageFile1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Statistical computations on image pixel intensities, i.e., means and standard deviations</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--label</b>, <b>-l</b></dt> 
<dd>Interpret voxel values as labels</dd> 
<dt><b>--gray</b>, <b>-g</b></dt> 
<dd>Interpret voxel values as gray values (default) <b>[This is the default]</b></dd> 
<dt><b>--log</b>, <b>-L</b></dt> 
<dd>Apply log() function to data</dd> 
<dt><b>--exp</b>, <b>-e</b></dt> 
<dd>Apply exp() function to data</dd> 
<dt><b>--num-bins</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of histogram bins. <b>[Default: 256]</b></dd> 
<dt><b>--column</b>, <b>-C</b></dt> 
<dd>Write statistics in column format rather than line format.</dd> 
<dt><b>--e-notation</b>, <b>-E</b></dt> 
<dd>Write floating point numbers in #e# notation (i.e., 1e-3 instead of 0.001)</dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Analyze region based on binary mask file <b>[Default: disabled]</b></dd> 
<dt><b>--Mask</b> <i>&lt;string&gt;</i>, <b>-M</b> <i>&lt;string&gt;</i></dt> 
<dd>Analyze regions separately based on mask file (label field). <b>[Default: NONE]</b></dd> 
<dt><b>--mask-output-all-up-to</b> <i>&lt;integer&gt;</i></dt> 
<dd>Output results for all mask values up to given value, even such that do not actually appear in the mask. <b>[Default: 0]</b></dd> 
<dt><b>--percentile</b> <i>&lt;double&gt;</i>, <b>-p</b> <i>&lt;double&gt;</i></dt> 
<dd>Add value to list of percentile to compute.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
