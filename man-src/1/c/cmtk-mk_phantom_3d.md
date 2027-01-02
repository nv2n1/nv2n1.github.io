---
title: "cmtk-mk_phantom_3d(1)"
name: "cmtk-mk_phantom_3d"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mk_phantom_3d/"
description: "mk_phantom_3d – Generate phantom image"
---

<p>mk_phantom_3d – Generate phantom image</p> <h2>SYNOPSIS</h2>
<pre><code>mk_phantom_3d [options] command0 [command1 ...] sphere x,y,z radius value box x0,y0,z0 x1,y1,z1 value</code></pre><h2>DESCRIPTION</h2>
<p>Generate 3D digital phantom images using a selection of drawing commands</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--dims</b> <i>&lt;string&gt;</i>, <b>-D</b> <i>&lt;string&gt;</i></dt> 
<dd>Set dimensions in voxels</dd> 
<dt><b>--voxel</b> <i>&lt;string&gt;</i>, <b>-V</b> <i>&lt;string&gt;</i></dt> 
<dd>Set voxel size in [mm]</dd> 
<dt><b>--coordinates</b></dt> 
<dd>Coordinate specification mode. Supported values: &quot;indexed&quot;, &quot;absolute&quot;, &quot;relative&quot;, where the default is &quot;indexed&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--indexed</b></dt> 
<dd>Use grid indexes to specify coordinates. For each dimension, the valid value range is [0,Dims-1]. <b>[This is the default]</b></dd> 
<dt><b>--absolute</b></dt> 
<dd>Use absolute volume coordinates. For each dimension, the valid range is [0,FOV].</dd> 
<dt><b>--relative</b></dt> 
<dd>Use relative volume coordinates. For each dimension, the valid range is [0,1].</dd>
</dl> <dl> 
<dt><b>--char</b>, <b>-c</b></dt> 
<dd>8 bits, signed</dd> 
<dt><b>--byte</b>, <b>-b</b></dt> 
<dd>8 bits, unsigned</dd> 
<dt><b>--short</b>, <b>-s</b></dt> 
<dd>16 bits, signed</dd> 
<dt><b>--ushort</b>, <b>-u</b></dt> 
<dd>16 bits, unsigned <b>[This is the default]</b></dd> 
<dt><b>--int</b>, <b>-i</b></dt> 
<dd>32 bits signed</dd> 
<dt><b>--float</b>, <b>-f</b></dt> 
<dd>32 bits floating point</dd> 
<dt><b>--double</b>, <b>-d</b></dt> 
<dd>64 bits floating point  </dd> 
<dt><b>--bg</b> <i>&lt;double&gt;</i>, <b>-B</b> <i>&lt;double&gt;</i></dt> 
<dd>Set the image background value (use to initialize newly created image). <b>[Default: 0]</b></dd> 
<dt><b>--import</b> <i>&lt;string&gt;</i>, <b>-I</b> <i>&lt;string&gt;</i></dt> 
<dd>Import image <b>[Default: NONE]</b></dd> 
<dt><b>--import-grid</b> <i>&lt;string&gt;</i></dt> 
<dd>Import image grid only, ignore data <b>[Default: disabled]</b></dd> 
<dt><b>--outfile</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>File name for output image <b>[Default: phantom.nii ]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
