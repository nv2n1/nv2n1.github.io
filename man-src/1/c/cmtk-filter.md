---
title: "cmtk-filter(1)"
name: "cmtk-filter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-filter/"
description: "filter – Filter a volume image"
---

<p>filter – Filter a volume image</p> <h2>SYNOPSIS</h2>
<pre><code>filter [options] input output filter [options] [-s,--studholme] input output average subject img0 [img1...] filter [options] [-R,--rohlfing] input output subject</code></pre><h2>DESCRIPTION</h2>
<p>This tool applies spatial filtering operators, including cnotent-sensitive opersators, based on selective Gaussian kernels.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--gaussian</b> <i>&lt;float&gt;</i>, <b>-g</b> <i>&lt;float&gt;</i></dt> 
<dd>Gaussian filter width (sigma) <b>[Default: disabled]</b></dd> 
<dt><b>--radius</b> <i>&lt;float&gt;</i>, <b>-r</b> <i>&lt;float&gt;</i></dt> 
<dd>Filter radius (truncated outside) <b>[Default: 2]</b></dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Binary mask file name <b>[Default: NONE]</b></dd> 
<dt><b>--studholme</b>, <b>-s</b></dt> 
<dd>Use Studholme's consistent filtering</dd> 
<dt><b>--bin-width</b> <i>&lt;float&gt;</i>, <b>-b</b> <i>&lt;float&gt;</i></dt> 
<dd>Intensity bin width for consistent filtering <b>[Default: 10]</b></dd> 
<dt><b>--rohlfing</b>, <b>-R</b></dt> 
<dd>Use Rohlfing's single-image consistent filtering</dd> 
<dt><b>--intensity-gaussian</b> <i>&lt;float&gt;</i>, <b>-G</b> <i>&lt;float&gt;</i></dt> 
<dd>Intensity gaussian sigma for consistent filtering <b>[Default: 0]</b></dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly created image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
