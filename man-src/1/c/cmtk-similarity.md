---
title: "cmtk-similarity(1)"
name: "cmtk-similarity"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-similarity/"
description: "similarity – Image similarity"
---

<p>similarity – Image similarity</p> <h2>SYNOPSIS</h2>
<pre><code>similarity Image0 Image1</code></pre><h2>DESCRIPTION</h2>
<p>Compute similarity measures such as intensity difference or label overlaps between two images.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--outside-bg</b></dt> 
<dd>Assume voxels outside floating image to be background</dd> 
<dt><b>--pad0</b> <i>&lt;double&gt;</i></dt> 
<dd>Define padding value for reference image <b>[Default: disabled]</b></dd> 
<dt><b>--pad1</b> <i>&lt;double&gt;</i></dt> 
<dd>Define padding value for floating image <b>[Default: disabled]</b></dd> 
<dt><b>--grey</b>, <b>-g</b></dt> 
<dd>Image pixels are intensities <b>[This is the default]</b></dd> 
<dt><b>--labels</b>, <b>-l</b></dt> 
<dd>Image pixels are labels</dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Mask file for optional region-based analysis <b>[Default: NONE]</b></dd> 
<dt><b>--force-max</b> <i>&lt;integer&gt;</i></dt> 
<dd>Force maximum label value <b>[Default: 0]</b></dd> 
<dt><b>--histogram-text-file</b> <i>&lt;string&gt;</i></dt> 
<dd>Output file name for histogram (plain text format). <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
