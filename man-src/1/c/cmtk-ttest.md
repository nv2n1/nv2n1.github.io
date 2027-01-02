---
title: "cmtk-ttest(1)"
name: "cmtk-ttest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-ttest/"
description: "ttest – T-tests"
---

<p>ttest – T-tests</p> <h2>SYNOPSIS</h2>
<pre><code>ttest [options] imageX0 [imageX1 ...] -- imageY0 [imageY1] ... ttest [options] --symmetric imageX0 [imageX1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Pixelwise tests of statistical significance. Also compute correlations and z-scores</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--log</b>, <b>-l</b></dt> 
<dd>Use log data for testing</dd> 
<dt><b>--abs</b>, <b>-a</b></dt> 
<dd>Use absolute data for testing</dd> 
<dt><b>--abs-out</b>, <b>-A</b></dt> 
<dd>Generate absolute (unsigned) data</dd> 
<dt><b>--invert</b>, <b>-i</b></dt> 
<dd>Invert data, i.e., subtract from 1.0</dd> 
<dt><b>--short</b>, <b>-s</b></dt> 
<dd>Convert probabilities to short (and scale by 1000)</dd> 
<dt><b>--paired</b>, <b>-p</b></dt> 
<dd>Compute paired t-test [default: groupwise]</dd> 
<dt><b>--cross-correlation</b>, <b>-c</b></dt> 
<dd>Compute paired cross-correlation</dd> 
<dt><b>--zscores</b>, <b>-Z</b></dt> 
<dd>Compute z-scores of test (y) distribution averages</dd> 
<dt><b>--text</b>, <b>-t</b></dt> 
<dd>Text file input and output rather than image files.</dd> 
<dt><b>--mask</b> <i>&lt;string&gt;</i>, <b>-m</b> <i>&lt;string&gt;</i></dt> 
<dd>Mask file name <b>[Default: NONE]</b></dd> 
<dt><b>--outfile</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output file name <b>[Default: ttest.nii ]</b></dd> 
<dt><b>--tstats-file</b> <i>&lt;string&gt;</i></dt> 
<dd>T-statistics output file name (for correlation: p-value output file) <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
