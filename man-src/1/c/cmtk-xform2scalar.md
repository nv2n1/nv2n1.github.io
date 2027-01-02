---
title: "cmtk-xform2scalar(1)"
name: "cmtk-xform2scalar"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-xform2scalar/"
description: "xform2scalar – Extract scalar measures from transformations and deformation fields"
---

<p>xform2scalar – Extract scalar measures from transformations and deformation fields</p> <h2>SYNOPSIS</h2>
<pre><code>xform2scalar InputImage XformList</code></pre><h2>DESCRIPTION</h2>
<p>This tool extracts scalar measures from transformations and deformation fields, sampled at grid locations, and writes the results to an image. Examples of supported scalar measures are: x,y,z component of the transformation, magnitude of the transformation, and Jacobian determinants.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--xml</b></dt> 
<dd>Write command line syntax specification in XML markup (for Slicer integration).</dd> 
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
</dl> <h3>Operating Options</h3>
<dl> 
<dt><b>--mode</b></dt> 
<dd>Mode of operation: type of scalar measure to be extracted. Supported values: &quot;x-component&quot;, &quot;y-component&quot;, &quot;z-component&quot;, &quot;magnitude&quot;, where the default is &quot;magnitude&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--x-component</b></dt> 
<dd>X component of transformation vector.</dd> 
<dt><b>--y-component</b></dt> 
<dd>Y component of transformation vector.</dd> 
<dt><b>--z-component</b></dt> 
<dd>Z component of transformation vector.</dd> 
<dt><b>--magnitude</b></dt> 
<dd>Magnitude of the transformation vector. <b>[This is the default]</b></dd>
</dl> <dl> 
<dt><b>--warp-only</b>, <b>-w</b></dt> 
<dd>Output warp component only (excluding affine).</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--type</b></dt> 
<dd>Scalar data type of output image. Supported values: &quot;float&quot;, &quot;double&quot;, where the default is &quot;double&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--float</b></dt> 
<dd>Single-precision float.</dd> 
<dt><b>--double</b></dt> 
<dd>Double-precision float. <b>[This is the default]</b></dd>
</dl> <dl> 
<dt><b>--output</b> <i>&lt;image-path&gt;</i>, <b>-o</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Output path for image with extracted scalar data. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
