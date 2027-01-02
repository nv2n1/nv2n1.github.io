---
title: "cmtk-sequence(1)"
name: "cmtk-sequence"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-sequence/"
description: "sequence – Value sequence"
---

<p>sequence – Value sequence</p> <h2>DESCRIPTION</h2>
<p>Analyze sequence of numerical values, which is read from standard input</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--thresh</b> <i>&lt;double&gt;</i>, <b>-t</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum value threshold. All values above are ignored. <b>[Default: disabled]</b></dd> 
<dt><b>--abs</b>, <b>-a</b></dt> 
<dd>Use absolute values.</dd>
</dl> <h3>Histogram Options</h3>
<dl> 
<dt><b>--histogram-min</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum of the histogram value range. All values below this will be counted in the first histogram bin. <b>[Default: disabled]</b></dd> 
<dt><b>--histogram-max</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum of the histogram value range. All values above this will be counted in the last histogram bin. <b>[Default: disabled]</b></dd> 
<dt><b>--histogram-bins</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of histogram bins. <b>[Default: 1000]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--format</b> <i>&lt;string&gt;</i>, <b>-f</b> <i>&lt;string&gt;</i></dt> 
<dd>Output number format in printf() style. <b>[Default: %.6f ]</b></dd> 
<dt><b>--write-histogram</b> <i>&lt;string&gt;</i></dt> 
<dd>Path for optional histogram output in comma-separated (CSV) format. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
