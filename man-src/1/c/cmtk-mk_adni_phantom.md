---
title: "cmtk-mk_adni_phantom(1)"
name: "cmtk-mk_adni_phantom"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mk_adni_phantom/"
description: "mk_adni_phantom – Generate ADNI phantom image"
---

<p>mk_adni_phantom – Generate ADNI phantom image</p> <h2>SYNOPSIS</h2>
<pre><code>mk_adni_phantom OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>Generate image of the ADNI structural imaging calibration phantom (a.k.a. Magphan EMR051).</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--resolution</b> <i>&lt;double&gt;</i></dt> 
<dd>Set output image resolution in [mm] <b>[Default: 1]</b></dd> 
<dt><b>--labels</b></dt> 
<dd>Draw each marker sphere with a label value defined by its index in the marker table. Otherwise, estimated T1 is used.</dd> 
<dt><b>--write-labels</b> <i>&lt;string&gt;</i></dt> 
<dd>Optional path to write text file with label names. <b>[Default: NONE]</b></dd> 
<dt><b>--write-landmarks</b> <i>&lt;string&gt;</i></dt> 
<dd>Optional path to write text file with landmark locations. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
