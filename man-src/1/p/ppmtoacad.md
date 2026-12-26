---

title: "ppmtoacad(1)"
name: "ppmtoacad"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmtoacad/"
description: "ppmtoacad – convert PPM to Autocad database or slide"
---

<p>ppmtoacad – convert PPM to Autocad database or slide</p>
 <h2>SYNOPSIS</h2>
<p>ppmtoacad</p><p>[-dxb]</p><p>[-poly]</p><p>[-background color]</p><p>[-white]</p><p>[-aspect ratio]</p><p>[-8]</p><p>[ppmfile]</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>ppmtoacad</b> reads a PPM image as input and produces an Autocad® slide file or binary database import (.dxb) file as output. If you don't specify <i>ppmfile</i>, <b>ppmtoacad</b> takes the input from Standard Input.</p>
<p>(Typographical note: the name of Autocad is often rendered as AutoCAD. Netpbm documentation uses standard American typography, wherein that is not a valid form of capitalization).</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>ppmtoacad</b> recognizes the following command line options:</p>
<p>You may abbreviate any option to its shortest unique prefix.</p>

<dl> 
<dt><b>-dxb</b></dt> 
<dd><b>ppmtoacad</b> writes an Autocad binary database import (.dxb) file. You read this file with the DXBIN command and, once loaded, it becomes part of the Autocad geometrical database, so you can view and edit it like any other object. Each sequence of identical pixels becomes a separate object in the database; this can result in very large Autocad drawing files. However, if you want to trace over a bitmap, it lets you zoom and pan around the bitmap as you wish.  </dd> 
<dt><b>-poly</b></dt> 
<dd>If you don't specify the <b>-dxb</b> option, <b>ppmtoacad</b> generates an Autocad slide file. Normally each row of pixels is represented by an Autocad line entity. If you specify <b>-poly</b>, <b>ppmtoacad</b> renders the pixels as filled polygons. If you view the slide on a display with higher resolution than the source image, this will cause the pixels to expand instead of appearing as discrete lines against the screen background color. Regrettably, this representation yields slide files which occupy more storage space and take longer to display.  </dd> 
<dt><b>-background</b> <i>color</i></dt> 
<dd>Most Autocad display drivers can be configured to use any available color as the screen background. Some users prefer a black screen background, others white, while splinter groups advocate burnt ocher, tawny puce, and shocking gray. Discarding pixels whose closest Autocad color representation is equal to the background color can substantially reduce the size of the Autocad database or slide file needed to represent a bitmap. If you don't specify <b>-background</b>, <b>ppmtoacad</b> assumes the screen background color to be black. You may specify any Autocad color number as the screen background; <b>ppmtoacad</b> assumes color numbers to specify the hues defined in the standard Autocad 256 color palette.  </dd> 
<dt><b>-white</b></dt> 
<dd>Since many Autocad users choose a white screen background, this option is provided as a short-cut. Specifying <b>-white</b> is identical in effect to <b>-background 7</b>.  </dd> 
<dt><b>-aspect</b> <i>ratio</i></dt> 
<dd>If the source image had non-square pixels (which means it is not standard PPM), specify the ratio of the pixel width to pixel height as <i>ratio</i>. <b>ppmtoacad</b> will correct the resulting slide or .dxb file so that pixels on the Autocad screen will be square. For example, to correct an image made for a 320x200 VGA/MCGA screen, specify <b>-aspect 0.8333</b>.  </dd> 
<dt><b>-8</b></dt> 
<dd>Restricts the colors in the output file to the 8 RGB shades.   </dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Autocad has a fixed palette of 256 colors, distributed along the hue, lightness, and saturation axes. So it may poorly render images which contain many nearly-identical colors, or colors not closely approximated by Autocad's palette.</p>
<p><b>ppmtoacad</b> works best if the system displaying its output can display the full 256 color Autocad palette. Monochrome, 8 color, and 16 color configurations will produce less than optimal results.</p>
<p>When creating a .dxb file or a slide file with the <b>-poly</b> option, <b>ppmtoacad</b> finds both vertical and horizontal runs of identical pixels and consolidates them into rectangular regions to reduce the size of the output file. This is effective for images with large areas of constant color but it's no substitute for true raster to vector conversion. In particular, this process does not optimize thin diagonal lines at all.</p>
<p>Output files can be huge.</p>
 <h2>SEE ALSO</h2>
<p>Autocad Reference Manual: <i>Slide File Format</i> and <i>Binary</i> <i>Drawing Interchange (DXB) Files</i>, <b>ppm</b>(1)</p>
 <h2>AUTHOR</h2>
<pre>John Walker
Autodesk SA
Avenue des Champs-Montants 14b
CH-2074 MARIN
Suisse/Schweiz/Svizzera/Svizra/Switzerland
    <b>Usenet:</b><i>kelvin@Autodesk.com</i>
    <b>Fax:</b>038/33 88 15
    <b>Voice:</b>038/33 76 33
</pre>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided &quot;as is&quot; without express or implied warranty.</p>
<p>Autocad and Autodesk are registered trademarks of Autodesk, Inc.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/ppmtoacad.html</b></dd>
</dl>
