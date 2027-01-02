---
title: "cmtk-lmsba(1)"
name: "cmtk-lmsba"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-lmsba/"
description: "lmsba – Local voting."
---

<p>lmsba – Local voting.</p> <h2>SYNOPSIS</h2>
<pre><code>lsba [options] targetImage atlasIntensity1 atlasLabels1 [atlasIntensity2 atlasLabels2 [...]]</code></pre><h2>DESCRIPTION</h2>
<p>This tool combines multiple multi-class segmentations from co-registered and reformatted atlases using locally-weighted Shape-Based Averaging.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--set-padding-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Set padding value for input intensity images. Pixels with this value will be ignored. <b>[Default: disabled]</b></dd>
</dl> <h3>Label Combination Options</h3>
<dl> 
<dt><b>--patch-radius</b> <i>&lt;none&gt;</i></dt> 
<dd>Radius of image patch (in pixels) used for local similarity computation. <b>[Default: 5]</b></dd> 
<dt><b>--search-radius</b> <i>&lt;none&gt;</i></dt> 
<dd>Search radius for local image patch matching. The algorithm finds the best-matching patch within this radius by exhaustive search. <b>[Default: 0]</b></dd> 
<dt><b>--no-local-outliers</b></dt> 
<dd>Detect and exclude local outliers in the Shape Based Averaging procedure.</dd> 
<dt><b>--no-global-outliers</b></dt> 
<dd>Detect and exclude global outliers by removing poorly correlated atlases prior to local SBA procedure.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>File system path for the output image. <b>[Default: lsbo.nii ]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
