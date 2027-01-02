---
title: "cmtk-pxsearch(1)"
name: "cmtk-pxsearch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-pxsearch/"
description: "pxsearch – Search image neighborhoods for pixels."
---

<p>pxsearch – Search image neighborhoods for pixels.</p> <h2>SYNOPSIS</h2>
<pre><code>pxsearch InputImage</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads an image file, as well as a list of pixel coordinates from standard input. For each pixel, a local neighbourhood in the image is searched for the maximum value. The location of the maximum is then written to standard output.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--input-coordinates</b></dt> 
<dd>Coordinate specification mode for program input. Supported values: &quot;absolute&quot;, &quot;indexed&quot;, &quot;relative&quot;, &quot;physical&quot;, where the default is &quot;absolute&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--absolute</b></dt> 
<dd>Use absolute volume coordinates. For each dimension, the valid range is [0,FOV]. <b>[This is the default]</b></dd> 
<dt><b>--indexed</b></dt> 
<dd>Use grid indexes to specify coordinates. For each dimension, the valid value range is [0,Dims-1].</dd> 
<dt><b>--relative</b></dt> 
<dd>Use relative volume coordinates. For each dimension, the valid range is [0,1].</dd> 
<dt><b>--physical</b></dt> 
<dd>Use physical volume coordinates. Each given location is transformed into image coordinates via the inverse of the images's index-to-physical space matrix.</dd>
</dl> <dl> 
<dt><b>--output-coordinates</b></dt> 
<dd>Coordinate specification mode for program output. Supported values: &quot;absolute&quot;, &quot;indexed&quot;, &quot;relative&quot;, &quot;physical&quot;, where the default is &quot;absolute&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--absolute</b></dt> 
<dd>Use absolute volume coordinates. For each dimension, the valid range is [0,FOV]. <b>[This is the default]</b></dd> 
<dt><b>--indexed</b></dt> 
<dd>Use grid indexes to specify coordinates. For each dimension, the valid value range is [0,Dims-1].</dd> 
<dt><b>--relative</b></dt> 
<dd>Use relative volume coordinates. For each dimension, the valid range is [0,1].</dd> 
<dt><b>--physical</b></dt> 
<dd>Use physical volume coordinates. Each given location is transformed into image coordinates via the inverse of the images's index-to-physical space matrix.</dd>
</dl> <dl> 
<dt><b>--radius</b> <i>&lt;string&gt;</i></dt> 
<dd>Radius of the search region in pixels (specified either as triple &quot;rX,rY,rZ&quot;, or a single value, &quot;rXYZ&quot;). The region searched is [2*rX+1,2*rY+1,2*rZ+1] pixels large, centered at the input location (but cropped at the image boundary). <b>[Default: 1 ]</b></dd> 
<dt><b>--no-reorient</b></dt> 
<dd>Disable image reorientation into RAS alignment.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
