---
title: "jpegpixi(1)"
name: "jpegpixi"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpegpixi/"
description: "jpegpixi – interpolate pixels in JFIF (JPEG) image files"
---

<p>jpegpixi – interpolate pixels in JFIF (JPEG) image files</p> <h2>SYNOPSIS</h2>
<pre><code>jpegpixi [OPTION]... SOURCE DEST [[D:]X,Y[,S]|[,SX,SY]]...</code></pre><h2>DESCRIPTION</h2>
<p>Jpegpixi interpolates pixels or pixel blocks in JFIF images files (commonly referred to as &quot;JPEG images&quot;). This is useful to correct images from a digital camera with CCD defects. Only DCT blocks which contain pixels to be interpolated are decoded and re-encoded, and the re-encoding is performed with exactly the same parameters with which the image has originally been encoded. Therefore, the image quality is preserved as much as possible.</p>
<p><i>SOURCE</i> and <i>DEST</i> are the filenames of the source file and the destination file, respectively. In both cases, <b>-</b> can be used, which refers to standard input or standard output.</p>
<p>The destination filename is followed by any number of pixel or pixel block specifications. It starts with an optional direction specifier (<i>D</i>), which can be <b>2</b> for 2-dimensional interpolation (the default), <b>V</b> or <b>v</b> for 1-dimensional vertical interpolation (e.g. to remove horizontal stripes), or <b>H</b> or <b>h</b> for 1-dimensional horizontal interpolation. <i>X</i>,<i>Y</i> are the coordinates of the pixel or the upper-left corner of the pixel block. <i>S</i> is the size of the pixel block (1 by default). Alternatively, separate sizes can be specified for the width (<i>SX</i>) and the height (<i>SY</i>).</p>
<p>All numbers (<i>X</i>, <i>Y</i>, <i>S</i>, <i>SX</i>, <i>SY</i>) can be expressed as absolute coordinates/sizes or percentages of the image size. If a number is followed by a percent character (<b>%</b>), it is interpreted as a percentage, otherwise as an absolute number.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>FILE</i>, <b>--blocks-file</b>=<i>FILE</i></dt> 
<dd>Read pixel block specifications from file <i>FILE</i> in addition to the command line. The file should contain one specification ([<i>D</i>:]<i>X</i>,<i>Y</i>[,<i>S</i>]|[,<i>SX</i>,<i>SY</i>]) per line. Empty lines are ignored. The file may also contain comments, which start with an octothorpe (<b>#</b>) and extend to the end of the line.</dd> 
<dt><b>-m</b> <i>METHOD</i>, <b>--method</b>=<i>METHOD</i></dt> 
<dd>Use interpolation method <i>METHOD</i> (default: <b>linear</b>). See section INTERPOLATION METHODS below.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display the coordinates and size of each pixel block that is interpolated.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Display information about the image, such as the size of the image, the colorspace in which it is encoded, and sampling rates for the different components.</dd> 
<dt><b>-s</b>, <b>--strip</b></dt> 
<dd>Do not copy comment and extra markers from the source to the destination file. This strips preview images, EXIF data, and similar information.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a short help text and exit immediately.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit immediately.</dd>
</dl> <h2>INTERPOLATION METHODS</h2>
<dl> 
<dt><b>0</b>, <b>av</b>, <b>average</b></dt> 
<dd>The pixels adjacent to the pixel block are averaged. The resulting color is assigned to all pixels in the block. For 1-dimensional interpolation, this is done separately for one pixel wide, horizontal or vertical stripes.</dd> 
<dt><b>1</b>, <b>li</b>, <b>linear</b></dt> 
<dd>The pixels which have a distance of 1 from the pixel block are used to calculate a bilinear surface (2-dim), or a group of linear curves (1-dim), which is then used to assign colors to the pixels in the block.</dd> 
<dt><b>2</b>, <b>qu</b>, <b>quadratic</b></dt> 
<dd>The pixels which have a distance of 2 or less from the pixel block are used to calculate a biquadratic surface (2-dim), or a group of quadratic curves (1-dim), which is then used to assign colors to the pixels in the block.</dd> 
<dt><b>3</b>, <b>cu</b>, <b>cubic</b></dt> 
<dd>The pixels which have a distance of 3 or less from the pixel block are used to calculate a bicubic surface (2-dim), or a group of cubic curves (1-dim), which is then used to assign colors to the pixels in the block.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to &lt;martin-jpegpixi@zero-based.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002, 2003, 2004, 2005 Martin Dickopp</p>
<p>Jpegpixi is free software; it may be copied and/or modified under the terms of the GNU General Public License version 2 or (at your option) any later version. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>jpeghotp</b>(1)</p>
<p>The jpegpixi homepage: http://www.zero-based.org/software/jpegpixi/</p>
