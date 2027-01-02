---
title: "cmtk-split(1)"
name: "cmtk-split"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-split/"
description: "split – Split images"
---

<p>split – Split images</p> <h2>SYNOPSIS</h2>
<pre><code>split InputImage OutputImagePattern</code></pre><h2>DESCRIPTION</h2>
<p>Split volume image into sub-images, i.e., to separate interleaved images into passes</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Orientation Options</h3>
<dl> 
<dt><b>--slice-orientation</b></dt> 
<dd>Define slice axis for splitting. Supported values: &quot;axial&quot;, &quot;sagittal&quot;, &quot;coronal&quot;, &quot;interleave-x&quot;, &quot;interleave-y&quot;, &quot;interleave-z&quot;, where the default is &quot;axial&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--axial</b>, <b>-a</b></dt> 
<dd>Interleaved axial images <b>[This is the default]</b></dd> 
<dt><b>--sagittal</b>, <b>-s</b></dt> 
<dd>Interleaved sagittal images</dd> 
<dt><b>--coronal</b>, <b>-c</b></dt> 
<dd>Interleaved coronal images</dd> 
<dt><b>--interleave-x</b>, <b>-x</b></dt> 
<dd>Interleaved along x axis</dd> 
<dt><b>--interleave-y</b>, <b>-y</b></dt> 
<dd>Interleaved along y axis</dd> 
<dt><b>--interleave-z</b>, <b>-z</b></dt> 
<dd>Interleaved along z axis <b>[This is the default]</b></dd>
</dl> <h3>Splitting Options</h3>
<dl> 
<dt><b>--factor</b> <i>&lt;integer&gt;</i>, <b>-f</b> <i>&lt;integer&gt;</i></dt> 
<dd>Interleave factor. This is the number of subimages generated. If this is set to zero, a separate 2D output image is generated for each slice in the input (in the given slice orientation). <b>[Default: 2]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--padded</b>, <b>-p</b></dt> 
<dd>Padded output, i.e., fill in removed slices</dd> 
<dt><b>--output-xform-path</b> <i>&lt;string&gt;</i></dt> 
<dd>Optional path template (fprintf-style) for output affine transformation that maps input image coordinates to each output image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
