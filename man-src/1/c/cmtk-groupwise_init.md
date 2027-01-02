---
title: "cmtk-groupwise_init(1)"
name: "cmtk-groupwise_init"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-groupwise_init/"
description: "groupwise_init – Affine initialization for groupwise registration"
---

<p>groupwise_init – Affine initialization for groupwise registration</p> <h2>SYNOPSIS</h2>
<pre><code>groupwise_init [options] image0 [image1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute initial affine alignment for a group of input images, which can be used as an input for groupwise registration</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--template</b> <i>&lt;string&gt;</i>, <b>-t</b> <i>&lt;string&gt;</i></dt> 
<dd>Input filename for pre-defined template image. <b>[Default: NONE]</b></dd> 
<dt><b>--output-root</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Root directory for all output files. <b>[Default: NONE]</b></dd> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output filename for groupwise registration archive. <b>[Default: groupwise.xforms ]</b></dd> 
<dt><b>--output-average</b> <i>&lt;string&gt;</i></dt> 
<dd>Output filename for registered average image. <b>[Default: average.nii ]</b></dd> 
<dt><b>--average-cubic</b></dt> 
<dd>Use cubic (rather than linear) interpolation for average image.</dd> 
<dt><b>--no-output-average</b></dt> 
<dd>Do not write average image.</dd> 
<dt><b>--align-centers-of-mass</b></dt> 
<dd>Initially align centers of mass rather than centers of bounding boxes.</dd> 
<dt><b>--init-scales</b></dt> 
<dd>Initialize scale factors using first-order moments</dd> 
<dt><b>--center-template</b></dt> 
<dd>Center aligned images in template grid field of view.</dd> 
<dt><b>--outputtype</b></dt> 
<dd>Scalar data type for the output average image. Supported values: &quot;char&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;ushort&quot;, &quot;int&quot;, &quot;uint&quot;, &quot;float&quot;, &quot;double&quot;, where the default is &quot;float&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--char</b></dt> 
<dd>8 bits, signed</dd> 
<dt><b>--byte</b></dt> 
<dd>8 bits, unsigned</dd> 
<dt><b>--short</b></dt> 
<dd>16 bits, signed</dd> 
<dt><b>--ushort</b></dt> 
<dd>16 bits, unsigned</dd> 
<dt><b>--int</b></dt> 
<dd>32 bits signed</dd> 
<dt><b>--uint</b></dt> 
<dd>32 bits unsigned</dd> 
<dt><b>--float</b></dt> 
<dd>32 bits floating point <b>[This is the default]</b></dd> 
<dt><b>--double</b></dt> 
<dd>64 bits floating point  </dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
