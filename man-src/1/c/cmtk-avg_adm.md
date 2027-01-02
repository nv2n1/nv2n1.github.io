---
title: "cmtk-avg_adm(1)"
name: "cmtk-avg_adm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-avg_adm/"
description: "avg_adm – Average using ADM"
---

<p>avg_adm – Average using ADM</p> <h2>SYNOPSIS</h2>
<pre><code>avg_adm [options] list0 [list1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute average-shape average-intensity images and deformation maps using an active deformation model.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--label</b>, <b>-l</b></dt> 
<dd>Label mode (as opposed to grey)</dd> 
<dt><b>--set-padding</b> <i>&lt;float&gt;</i></dt> 
<dd>Set padding value in input files <b>[Default: disabled]</b></dd> 
<dt><b>--replace-padding</b> <i>&lt;float&gt;</i></dt> 
<dd>Replace padding value in input files <b>[Default: disabled]</b></dd> 
<dt><b>--pad-out</b> <i>&lt;double&gt;</i>, <b>-p</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value for output file <b>[Default: disabled]</b></dd> 
<dt><b>--jacobian</b>, <b>-j</b></dt> 
<dd>Average Jacobian determinants of deformations.</dd> 
<dt><b>--auto-scale</b>, <b>-a</b></dt> 
<dd>Auto-scale image intensities</dd> 
<dt><b>--char</b></dt> 
<dd>Output is 8 bits, signed [default: automatic]</dd> 
<dt><b>--byte</b></dt> 
<dd>Output is 8 bits, unsigned</dd> 
<dt><b>--short</b></dt> 
<dd>Output is 16 bits, signed</dd> 
<dt><b>--ushort</b></dt> 
<dd>Output is 16 bits, unsigned</dd> 
<dt><b>--int</b></dt> 
<dd>Output is 32 bits signed</dd> 
<dt><b>--float</b></dt> 
<dd>Output is 32 bits floating point</dd> 
<dt><b>--double</b></dt> 
<dd>Output is 64 bits floating point  </dd> 
<dt><b>--no-scale-model</b>, <b>-S</b></dt> 
<dd>Exclude scale from statistical deformation model</dd> 
<dt><b>--no-ref-model</b>, <b>-R</b></dt> 
<dd>Exclude reference coordinate frame from deformation model</dd> 
<dt><b>--no-ref-data</b>, <b>-r</b></dt> 
<dd>Exclude reference data from averaging</dd> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output file name [FORMAT:]path <b>[Default: NONE]</b></dd> 
<dt><b>--input-warp</b> <i>&lt;string&gt;</i>, <b>-I</b> <i>&lt;string&gt;</i></dt> 
<dd>Input file name for average warp <b>[Default: NONE]</b></dd> 
<dt><b>--output-warp</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Output file name for average warp <b>[Default: NONE]</b></dd> 
<dt><b>--with-affine</b>, <b>-A</b></dt> 
<dd>Include affine component of first warp in output</dd> 
<dt><b>--nn</b></dt> 
<dd>Use nearest neigbor interpolation</dd> 
<dt><b>--cubic</b></dt> 
<dd>Use tri-cubic interpolation</dd> 
<dt><b>--replace-from</b> <i>&lt;string&gt;</i></dt> 
<dd>Replace from pattern</dd> 
<dt><b>--replace-to</b> <i>&lt;string&gt;</i></dt> 
<dd>Replace to pattern</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
