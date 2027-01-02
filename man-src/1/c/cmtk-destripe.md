---
title: "cmtk-destripe(1)"
name: "cmtk-destripe"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-destripe/"
description: "destripe – Destripe volume image data."
---

<p>destripe – Destripe volume image data.</p> <h2>SYNOPSIS</h2>
<pre><code>destripe InputImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>This program corrects stripe artifacts in acquired image stacks which can result from between-slice intensity scale differences.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Slice Orientation</h3>
<dl> 
<dt><b>--slice-axis</b></dt> 
<dd>Define slice direction axis: this is the through-slice direction of the acquisition. Supported values: &quot;guess-from-input&quot;, &quot;axial&quot;, &quot;sagittal&quot;, &quot;coronal&quot;, &quot;slice-x&quot;, &quot;slice-y&quot;, &quot;slice-z&quot;, where the default is &quot;guess-from-input&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--guess-from-input</b></dt> 
<dd>Guess from input image <b>[This is the default]</b></dd> 
<dt><b>--axial</b>, <b>-a</b></dt> 
<dd>Sliced axial images</dd> 
<dt><b>--sagittal</b>, <b>-s</b></dt> 
<dd>Sliced sagittal images</dd> 
<dt><b>--coronal</b>, <b>-c</b></dt> 
<dd>Sliced coronal images</dd> 
<dt><b>--slice-x</b>, <b>-x</b></dt> 
<dd>Sliced along x axis</dd> 
<dt><b>--slice-y</b>, <b>-y</b></dt> 
<dd>Sliced along y axis</dd> 
<dt><b>--slice-z</b>, <b>-z</b></dt> 
<dd>Sliced along z axis</dd>
</dl> <dl> 
<dt><b>--kernel-fwhm</b> <i>&lt;double&gt;</i></dt> 
<dd>Gaussian kernel full width at half maximum (FWHM) in units of slice indexes. <b>[Default: 1]</b></dd> 
<dt><b>--kernel-radius</b> <i>&lt;integer&gt;</i></dt> 
<dd>Truncate kernel radius to this many samples. By default, kernel width is determined to limit approximation error. <b>[Default: 0]</b></dd> 
<dt><b>--write-float</b></dt> 
<dd>Write output image in floating point representation. By default, write using input image pixel data type.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
