---
title: "cmtk-overlap(1)"
name: "cmtk-overlap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-overlap/"
description: "overlap – Overlap computation"
---

<p>overlap – Overlap computation</p> <h2>SYNOPSIS</h2>
<pre><code>overlap [options] image0 image1 [image2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute overlap measures between two or more images</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--pad-in</b> <i>&lt;double&gt;</i>, <b>-p</b> <i>&lt;double&gt;</i></dt> 
<dd>Define padding value for input images <b>[Default: disabled]</b></dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Mask file for optional region-based analysis <b>[Default: NONE]</b></dd> 
<dt><b>--num-labels</b> <i>&lt;integer&gt;</i>, <b>-N</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of label values [default: autodetect] <b>[Default: 0]</b></dd> 
<dt><b>--first-label</b> <i>&lt;integer&gt;</i>, <b>-f</b> <i>&lt;integer&gt;</i></dt> 
<dd>Index of first label value [default: 0]; labels below this one are ignored <b>[Default: 0]</b></dd> 
<dt><b>--by-label</b></dt> 
<dd>Analysis by label, i.e., separately for each label in given (detected) range</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
