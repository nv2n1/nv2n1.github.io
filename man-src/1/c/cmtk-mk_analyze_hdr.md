---
title: "cmtk-mk_analyze_hdr(1)"
name: "cmtk-mk_analyze_hdr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mk_analyze_hdr/"
description: "mk_analyze_hdr – Make Analyze header file"
---

<p>mk_analyze_hdr – Make Analyze header file</p> <h2>SYNOPSIS</h2>
<pre><code>mk_analyze_hdr [options] [output.nii]</code></pre><h2>DESCRIPTION</h2>
<p>Make header file according Analzye 7.5 format based on user-supplied parameters for geometry, data type, orientation, etc.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--offset</b> <i>&lt;float&gt;</i>, <b>-O</b> <i>&lt;float&gt;</i></dt> 
<dd>Binary data file offset <b>[Default: disabled]</b></dd> 
<dt><b>--byte</b>, <b>-b</b></dt> 
<dd>8 bits, unsigned (this is the default)</dd> 
<dt><b>--char</b>, <b>-c</b></dt> 
<dd>8 bits, signed</dd> 
<dt><b>--short</b>, <b>-s</b></dt> 
<dd>16 bits, signed</dd> 
<dt><b>--ushort</b>, <b>-u</b></dt> 
<dd>16 bits, unsigned</dd> 
<dt><b>--int</b>, <b>-i</b></dt> 
<dd>32 bits signed</dd> 
<dt><b>--float</b>, <b>-f</b></dt> 
<dd>32 bits floating point</dd> 
<dt><b>--double</b>, <b>-d</b></dt> 
<dd>64 bits floating point  </dd> 
<dt><b>--big-endian</b>, <b>-B</b></dt> 
<dd>Big endian data <b>[This is the default]</b></dd> 
<dt><b>--little-endian</b>, <b>-L</b></dt> 
<dd>Little endian data</dd> 
<dt><b>--axial</b></dt> 
<dd>Set slice orientation to axial (this is the default)</dd> 
<dt><b>--axial-flip</b></dt> 
<dd>Set slice orientation to reverse axial</dd> 
<dt><b>--sagittal</b></dt> 
<dd>Set slice orientation to sagittal</dd> 
<dt><b>--sagittal-flip</b></dt> 
<dd>Set slice orientation to reverse sagittal</dd> 
<dt><b>--coronal</b></dt> 
<dd>Set slice orientation to corona;</dd> 
<dt><b>--coronal-flip</b></dt> 
<dd>Set slice orientation to reverse coronal</dd> 
<dt><b>--legacy</b></dt> 
<dd>Legacy mode; do not write 'SRI1' tag into header</dd> 
<dt><b>--SRI1</b></dt> 
<dd>Force 'SRI1' tag even if not present in imported header</dd> 
<dt><b>--import</b> <i>&lt;string&gt;</i>, <b>-I</b> <i>&lt;string&gt;</i></dt> 
<dd>Import data from given header file. <b>[Default: NONE]</b></dd> 
<dt><b>--description</b> <i>&lt;string&gt;</i></dt> 
<dd>Set description string [max. 80 characters] <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
