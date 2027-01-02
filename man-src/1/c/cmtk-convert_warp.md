---
title: "cmtk-convert_warp(1)"
name: "cmtk-convert_warp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-convert_warp/"
description: "convert_warp – Convert nonrigd transformations."
---

<p>convert_warp – Convert nonrigd transformations.</p> <h2>SYNOPSIS</h2>
<pre><code>convert_warp InputPath OutputPath</code></pre><h2>DESCRIPTION</h2>
<p>This tool converts nonrigid B-spline free-format deformation coordinate transformations between different representations (e.g., absolute vs. relative vectors). Also creates fractional transformations.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--fractional</b> <i>&lt;float&gt;</i>, <b>-f</b> <i>&lt;float&gt;</i></dt> 
<dd>Write fractional deformation. Range: 0=affine to 1=full nonrigid; Default: 1 <b>[Default: -1]</b></dd> 
<dt><b>--deformation-only</b>, <b>-d</b></dt> 
<dd>Write only deformation part of transformation (minus global affine component)</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
