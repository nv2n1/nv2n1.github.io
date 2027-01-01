---
title: "r.out.mpeg(1)"
name: "r-out-mpeg"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-mpeg/"
description: "r.out.mpeg – Converts raster map series to MPEG movie."
---

<p><i></i><b>r.out.mpeg</b> - Converts raster map series to MPEG movie.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, animation</p> <h2>SYNOPSIS</h2>
<p>r.out.mpeg r.out.mpeg --help r.out.mpeg [-c] view1=name[,name,...] [view2=name[,name,...]] [view3=name[,name,...]] [view4=name[,name,...]] output=name [quality=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Convert on the fly, uses less disk space <br/> Requires r.out.ppm with stdout option</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>view1</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s) for view no.1</dd> 
<dt><b>view2</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s) for view no.2</dd> 
<dt><b>view3</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s) for view no.3</dd> 
<dt><b>view4</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s) for view no.4</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file</dd> 
<dt><b>quality</b>=<i>integer</i></dt> 
<dd>Quality factor (1 = highest quality, lowest compression) <br/> Options: <i>1-5</i> <br/> Default: <i>3</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.mpeg</i> is a tool for combining a series of GRASS raster maps into a single MPEG-1 (Motion Pictures Experts Group) format file. MPEG-1 is a &quot;lossy&quot; video compression format, so the quality of each resulting frame of the animation will be much diminished from the original raster image. The resulting output file may then be viewed using your favorite mpeg-format viewing program. MPEG-2 and MPEG-4 provide much better quality animations.</p>
<p>The user may define up to four &quot;views&quot;, or sub-windows, to animate simultaneously. e.g., View 1 could be rainfall, View 2 flooded areas, View 3 damage to bridges or levees, View 4 other economic damage, all animated as a time series. A black border 2 pixels wide is drawn around each view. There is an arbitrary limit of 400 files per view (400 animation frames). Temporary files are created in the conversion process, so lack of adequate tmp space could also limit the number of frames you are able to convert.</p>
<p>The environment variable GMPEG_SIZE is checked for a value to use as the dimension, in pixels, of the longest dimension of the animation image. If GMPEG_SIZE is not set, the animation size defaults to the rows &amp; columns in the current GRASS region, scaling if necessary to a default minimum size of 200 and maximum of 500. These size defaults are overridden when using the <b>-c</b> flag (see below). The resolution of the current GRASS region is maintained, independent of image size. Playback programs have to decode the compressed data &quot;on-the-fly&quot;, therefore smaller dimensioned animations will provide higher frame rates and smoother animations.</p>
<p>UNIX - style wild cards may be used with the command line version in place of a raster map name, but wild cards must be quoted.</p>
<p>A quality value of <b>quality=1</b> will yield higher quality images, but with less compression (larger MPEG file size). Compression ratios will vary depending on the number of frames in the animation, but an MPEG produced using <b>quality=5</b> will usually be about 60% the size of the MPEG produced using <b>quality=1</b>.</p> <h2>EXAMPLES</h2>
<pre>r.out.mpeg view1=&quot;rain[1-9]&quot;,&quot;rain1[0-2]&quot; view2=&quot;temp*&quot;
</pre>
<p>If the number of files differs for each view, the view with the fewest files will determine the number of frames in the animation.</p>
<p>With <b>-c</b> flag the module converts &quot;on the fly&quot;, uses less disk space by using <i>r.out.ppm</i> with stdout option to convert frames as needed instead of converting all frames to ppm before encoding. Only use when encoding a single view. Use of this option also overrides any size defaults, using the <b>CURRENTLY DEFINED GRASS REGION for the output size</b>. So be careful to set region to a reasonable size prior to encoding.</p> <h2>KNOWN ISSUES</h2>
<p>MPEG images must be 16-pixel aligned for successful compression, so if the rows &amp; columns of the calculated image size (scaled, with borders added) are not evenly divisible by 16, a few rows/columns will be cut off the bottom &amp; right sides of the image. The MPEG format is optimized to recognize image MOTION, so abrupt changes from one frame to another will cause a &quot;noisy&quot; encoding.</p> <h2>NOTES</h2>
<p>This program requires the program <i>mpeg_encode</i> (aka <i>ppmtompeg</i>):</p>
<p>MPEG-1 Video Software Encoder <br/> (Version 1.3; March 14, 1994)</p>
<p>Lawrence A. Rowe, Kevin Gong, Ketan Patel, and Dan Wallach Computer Science Division-EECS, Univ. of Calif. at Berkeley</p>
<p>Available from Berkeley: http://biowiki.org/BerkeleyMpegEncoder (Wayback machine) <br/> or as part of the netpbm package (<i>ppmtompeg</i>): https://netpbm.sourceforge.net</p>
<p>Use of the <b>-c</b> flag requires the <i>r.out.ppm</i> GRASS module with the <b>stdout</b> option.</p> <h2>SEE ALSO</h2>
<p><i>r.out.ppm</i></p> <h2>AUTHOR</h2>
<p>Bill Brown, U.S. Army Construction Engineering Research Laboratories</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.mpeg source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
