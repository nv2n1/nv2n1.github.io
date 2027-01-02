---
title: "cmtk-mat2dof(1)"
name: "cmtk-mat2dof"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mat2dof/"
description: "mat2dof – Matrix to degrees of freedom"
---

<p>mat2dof – Matrix to degrees of freedom</p> <h2>SYNOPSIS</h2>
<pre><code>mat2dof [options] &lt; matrix</code></pre><h2>DESCRIPTION</h2>
<p>Convert transformation matrix to degrees of freedom</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--matrix3x3</b>, <b>-3</b></dt> 
<dd>Only input upper left 3x3 submatrix.</dd> 
<dt><b>--transpose</b>, <b>-t</b></dt> 
<dd>Transpose input matrix.</dd> 
<dt><b>--pixel-size</b> <i>&lt;string&gt;</i></dt> 
<dd>For matrices in pixel space (i.e., mapping from grid index to physical coordinate), set image grid pixel size. <b>[Default: NONE]</b></dd>
</dl> <h3>Transformation Modifiers</h3>
<dl> 
<dt><b>--center</b> <i>&lt;string&gt;</i></dt> 
<dd>Set center x,y,z for rotation and scaling. <b>[Default: NONE]</b></dd> 
<dt><b>--offset</b> <i>&lt;string&gt;</i></dt> 
<dd>Set offset dx,dy,dz for translation. <b>[Default: NONE]</b></dd> 
<dt><b>--xlate</b> <i>&lt;string&gt;</i></dt> 
<dd>Translate result relative by given vector. <b>[Default: NONE]</b></dd> 
<dt><b>--inverse</b></dt> 
<dd>Output inverse transformation. Inversion happens after all other modifiers have been applied.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Write output transformation to this file <b>[Default: NONE]</b></dd> 
<dt><b>--list</b> <i>&lt;string&gt;</i></dt> 
<dd>Write output in list format to this archive (directory including 'registration' and 'studylist' files). <b>[Default: NONE]</b></dd> 
<dt><b>--append</b></dt> 
<dd>Append to output file rather than create a new one and overwrite exisiting files.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
