---
title: "cmtk-detect_spheres_matched_filter(1)"
name: "cmtk-detect_spheres_matched_filter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-detect_spheres_matched_filter/"
description: "detect_spheres_matched_filter – Detect spheres"
---

<p>detect_spheres_matched_filter – Detect spheres</p> <h2>SYNOPSIS</h2>
<pre><code>detect_spheres_matched_filter InputImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>This tool detects spherical objects in three-dimensional images.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--radius</b> <i>&lt;double&gt;</i>, <b>-r</b> <i>&lt;double&gt;</i></dt> 
<dd>Radius of spheres to detect in physical length units (typically mm). <b>[Default: 1]</b></dd> 
<dt><b>--filter-margin</b> <i>&lt;integer&gt;</i></dt> 
<dd>Half of filter margin width in pixels. This determines the extent of the region around the surface or the sphere where the detection filter is non-zero. <b>[Default: 2]</b></dd> 
<dt><b>--normalized</b></dt> 
<dd>Use intensity-normalized filter, effectively computing Normalized Cross Correlation between filter and image.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
