---
title: "cmtk-levelset(1)"
name: "cmtk-levelset"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-levelset/"
description: "levelset – Levelset segmentation"
---

<p>levelset – Levelset segmentation</p> <h2>SYNOPSIS</h2>
<pre><code>levelset InputImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>Levelset-type segmentation of foreground/background using minimum regional variance energy</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Main Options</h3>
<dl> 
<dt><b>--binarize</b>, <b>-b</b></dt> 
<dd>Binarize levelset and write as byte mask, rather than write floating-point levelset function itself.</dd>
</dl> <h3>These parameters control the initialization of the levelset function</h3>
<dl> 
<dt><b>--scale-initial-sphere</b> <i>&lt;double&gt;</i></dt> 
<dd>Scale factor to reduce or increase the size of the initial foreground region sphere. <b>[Default: 1]</b></dd>
</dl> <h3>These parameters control the evolution of the levelset function</h3>
<dl> 
<dt><b>--iterations</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Maximum number of iterations <b>[Default: 100]</b></dd> 
<dt><b>--force-iterations</b>, <b>-f</b></dt> 
<dd>Force given number of iterations, even when convergence has been detected</dd> 
<dt><b>--filter-sigma</b> <i>&lt;double&gt;</i>, <b>-s</b> <i>&lt;double&gt;</i></dt> 
<dd>Gaussian filter sigma in world coordinate units (e.g., mm) <b>[Default: 2]</b></dd> 
<dt><b>--delta</b> <i>&lt;double&gt;</i>, <b>-d</b> <i>&lt;double&gt;</i></dt> 
<dd>Time constant for levelset evolution; must be &gt; 0; larger is faster <b>[Default: 0.1]</b></dd> 
<dt><b>--levelset-threshold</b> <i>&lt;double&gt;</i>, <b>-t</b> <i>&lt;double&gt;</i></dt> 
<dd>Levelset threshold: levelset function is truncated at +/- this value <b>[Default: 1]</b></dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly created image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
