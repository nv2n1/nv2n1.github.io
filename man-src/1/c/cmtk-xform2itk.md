---
title: "cmtk-xform2itk(1)"
name: "cmtk-xform2itk"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-xform2itk/"
description: "xform2itk – Convert affine transformations to ITK format."
---

<p>xform2itk – Convert affine transformations to ITK format.</p> <h2>SYNOPSIS</h2>
<pre><code>xform2itk InputPath OutputPath</code></pre><h2>DESCRIPTION</h2>
<p>This tool converts coordinate transformations from CMTK format to ITK format and, in the process, also correct for differences in image coordinate conventions</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input parameters</h3>
<dl> 
<dt><b>--fixed-space</b> <i>&lt;string&gt;</i></dt> 
<dd>Change fixed image coordinate space (e.g., 'RAS', 'LPS', ...). This defaults to ITK standard space. <b>[Default: LPS ]</b></dd> 
<dt><b>--moving-space</b> <i>&lt;string&gt;</i></dt> 
<dd>Change moving image coordinate space (e.g., 'RAS', 'LPS', ...). This defaults to ITK standard space. <b>[Default: LPS ]</b></dd> 
<dt><b>--invert-input</b></dt> 
<dd>Invert input transformation before conversion</dd>
</dl> <h3>Output parameters</h3>
<dl> 
<dt><b>--fixed-image</b> <i>&lt;string&gt;</i></dt> 
<dd>Override transformation's fixed/reference image (if any) with this one. <b>[Default: NONE]</b></dd> 
<dt><b>--moving-image</b> <i>&lt;string&gt;</i></dt> 
<dd>Override transformation's moving/floating image (if any) with this one. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
