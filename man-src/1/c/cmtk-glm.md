---
title: "cmtk-glm(1)"
name: "cmtk-glm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-glm/"
description: "glm – General Linear Model"
---

<p>glm – General Linear Model</p> <h2>SYNOPSIS</h2>
<pre><code>glm [options] ctlfile imgfile_pattern [ctlfile imgfile_pattern ...]</code></pre><h2>DESCRIPTION</h2>
<p>Statistical modeling of pixel intensities in multiple images using a General Linear Model.</p>
<p>The independent variables of the model are defined in one of more control files. Each control file is a text file with one whitespace-separated column per independent variable.</p>
<p>The first line of the control file defines the variable names, i.e., the labels that identify each variable. Each following line contains one value per independent variable.</p>
<p>Example:</p>
<p> <br/> ID age sex <br/> 01 20 0 <br/> 02 30 1</p>
<p>Each control file name is followed by a file name pattern. In that pattern, a single '%s' place holder is replaced by the value found in the first column of each control file row. The resulting string is the path of the image read and associated with the model variables listed on that particular control file line.</p>
<p>Using the above control file example, the pattern 'images/subject%s.nii' would expand to the image file names 'images/subject01.nii' and 'images/subject02.nii'.</p>
<p>Multiple control files can be used, each with a different image file pattern.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input Settings</h3>
<dl> 
<dt><b>--crop</b> <i>&lt;string&gt;</i>, <b>-c</b> <i>&lt;string&gt;</i></dt> 
<dd>To save space/time, crop images: x0,y0,z0,x1,y1,z2</dd>
</dl> <h3>Model Settings</h3>
<dl> 
<dt><b>--normalize</b>, <b>-n</b></dt> 
<dd>Normalize model parameters w.r.t. data variances.</dd> 
<dt><b>--exp</b>, <b>-e</b></dt> 
<dd>Use exponential model rather than linear model.</dd>
</dl> <h3>Selection of Independent Variables</h3>
<dl> 
<dt><b>--exclude-constant</b>, <b>-x</b></dt> 
<dd>Exclude automatic constant parameter from model.</dd> 
<dt><b>--ignore-parameter</b> <i>&lt;string&gt;</i>, <b>-i</b> <i>&lt;string&gt;</i></dt> 
<dd>Ignore parameter with given NUMBER (0..n-1). Can be repeated.</dd> 
<dt><b>--select-parameter</b> <i>&lt;string&gt;</i>, <b>-s</b> <i>&lt;string&gt;</i></dt> 
<dd>Select parameter with given NAME for model. Can be repeated.</dd>
</dl> <h3>Output Settings</h3>
<dl> 
<dt><b>--output-pattern</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Filename pattern for output. <p> <br/> %s is replaced with image type ('fstat', 'tstat', or 'param') <br/> %d is replaced with independent variable number (0 for entire model) <br/> %s is replaced with independent variable name ('model' for entire model)</p> <p><b>[Default: model_%s_%02d_%s.nii ]</b></p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
