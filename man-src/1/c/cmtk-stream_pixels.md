---
title: "cmtk-stream_pixels(1)"
name: "cmtk-stream_pixels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-stream_pixels/"
description: "stream_pixels – Stream pixel data from one or more images to Standard Output."
---

<p>stream_pixels – Stream pixel data from one or more images to Standard Output.</p> <h2>SYNOPSIS</h2>
<pre><code>stream_pixels ImagePaths</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads one or more images and writes all their pixels to standard output in binary form. Optionally, each image can be reoriented to a specified anatomical orientation and/or converted to a different data type. This is useful for piping image data through a pipeline, e.g., the Camino DTI toolkit.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--reorient</b> <i>&lt;string&gt;</i></dt> 
<dd>Reorient all images to anatomy-based standard orientation, e.g., RAS or LPS for axial. Default: no reorientation. <b>[Default: NONE]</b></dd> 
<dt><b>--change-endian</b></dt> 
<dd>Change endianness. Default: native endianness.</dd> 
<dt><b>--convert</b></dt> 
<dd>Convert data to new scalar type. Default: no conversion. Supported values: &quot;char&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;ushort&quot;, &quot;int&quot;, &quot;uint&quot;, &quot;float&quot;, &quot;double&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--char</b></dt> 
<dd>8 bits, signed integer</dd> 
<dt><b>--byte</b></dt> 
<dd>8 bits, unsigned integer</dd> 
<dt><b>--short</b></dt> 
<dd>16 bits, signed integer</dd> 
<dt><b>--ushort</b></dt> 
<dd>16 bits, unsigned integer</dd> 
<dt><b>--int</b></dt> 
<dd>32 bits, signed integer</dd> 
<dt><b>--uint</b></dt> 
<dd>32 bits, unsigned integer</dd> 
<dt><b>--float</b></dt> 
<dd>32-bits, single-precision floating point</dd> 
<dt><b>--double</b></dt> 
<dd>64 bits, double-precision floating point</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
