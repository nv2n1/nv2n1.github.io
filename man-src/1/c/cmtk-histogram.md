---
title: "cmtk-histogram(1)"
name: "cmtk-histogram"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-histogram/"
description: "histogram – Image histogram"
---

<p>histogram – Image histogram</p> <h2>SYNOPSIS</h2>
<pre><code>histogram [options] image</code></pre><h2>DESCRIPTION</h2>
<p>Create a histogram of image intensities and write as tab-separated text file to standard output</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--nbins</b> <i>&lt;none&gt;</i>, <b>-n</b> <i>&lt;none&gt;</i></dt> 
<dd>Number of histogram bins (default: number of grey levels) <b>[Default: 0]</b></dd> 
<dt><b>--normalize</b>, <b>-N</b></dt> 
<dd>Normalize histogram to maximum 1.0</dd> 
<dt><b>--min</b> <i>&lt;double&gt;</i></dt> 
<dd>User-defined minimum value <b>[Default: disabled]</b></dd> 
<dt><b>--max</b> <i>&lt;double&gt;</i></dt> 
<dd>User-defined maximum value <b>[Default: disabled]</b></dd> 
<dt><b>--truncate</b>, <b>-t</b></dt> 
<dd>Truncate histogram (do not enter values outside range into first/last bin)</dd> 
<dt><b>--pad</b> <i>&lt;boolean&gt;</i></dt> 
<dd>Image padding value <b>[Default: disabled]</b></dd> 
<dt><b>--outfile</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>File name pattern for histograms <b>[Default: NONE]</b></dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>File name for multi-valued mask file <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
