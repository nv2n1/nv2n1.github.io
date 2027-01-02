---
title: "cmtk-make_initial_affine(1)"
name: "cmtk-make_initial_affine"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-make_initial_affine/"
description: "make_initial_affine – Initialize affine transformation"
---

<p>make_initial_affine – Initialize affine transformation</p> <h2>SYNOPSIS</h2>
<pre><code>make_initial_affine ReferenceImage FloatingImage OutputXform</code></pre><h2>DESCRIPTION</h2>
<p>Compute initial affine transformation by aligning centers of mass or principal axes</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Transformation construction control</h3>
<dl> 
<dt><b>--mode</b></dt> 
<dd>Mode selection for initialization Supported values: &quot;direction-vectors&quot;, &quot;centers-of-mass&quot;, &quot;principal-axes&quot;, &quot;identity&quot;, where the default is &quot;direction-vectors&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--direction-vectors</b></dt> 
<dd>Alignment based on image direction vectors <b>[This is the default]</b></dd> 
<dt><b>--centers-of-mass</b></dt> 
<dd>Alignment based on centers of mass (translation only)</dd> 
<dt><b>--principal-axes</b></dt> 
<dd>Alignment based on principal axes</dd> 
<dt><b>--identity</b></dt> 
<dd>Create only an identity transformation</dd>
</dl> <dl> 
<dt><b>--center-xform</b>, <b>-C</b></dt> 
<dd>Set transformation center (for rotation, scale) to center of reference image.</dd> 
<dt><b>--native-space</b></dt> 
<dd>Write transformation between the native image spaces, rather than in CMTK standard RAS space. This is the default when running this tool as a Slicer plugin.</dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly transformation from reference to floating image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
