---
title: "d.his(1)"
name: "d-his"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-his/"
description: "d.his – Displays the result obtained by combining hue, intensity, and saturation (HIS) values from user-specified input raster map layers."
---

<p><i></i><b>d.his</b> - Displays the result obtained by combining hue, intensity, and saturation (HIS) values from user-specified input raster map layers.</p> <h2>KEYWORDS</h2>
<p>display, graphics, color transformation, RGB, HIS, IHS</p> <h2>SYNOPSIS</h2>
<p>d.his d.his --help d.his [-n] hue=string [intensity=string] [saturation=string] [brighten=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Respect NULL values while drawing</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>hue</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of layer to be used for hue</dd> 
<dt><b>intensity</b>=<i>string</i></dt> 
<dd>Name of layer to be used for intensity</dd> 
<dt><b>saturation</b>=<i>string</i></dt> 
<dd>Name of layer to be used for saturation</dd> 
<dt><b>brighten</b>=<i>integer</i></dt> 
<dd>Percent to brighten intensity channel <br/> Options: <i>-99-99</i> <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.his</i> displays the result obtained by combining hue, intensity, and saturation (HIS) values from user-specified input raster map layers.</p>
<p><i>HIS</i> stands for hue, intensity, and saturation. This program produces a raster map layer providing a visually pleasing combination of hue, intensity, and saturation values from two or three user-specified raster map layers.</p>
<p>The human brain automatically interprets the vast amount of visual information available according to basic rules. Color, or <i>hue</i>, is used to categorize objects. Shading, or <i>intensity</i>, is interpreted as three-dimensional texturing. Finally, the degree of haziness, or <i>saturation</i>, is associated with distance or depth. This program allows data from up to three raster map layers to be combined into an image which retains the original information in terms of <i>hue</i>, <i>intensity</i>, and <i>saturation</i>.</p> <h2>OPTIONS</h2>
<p>This program can be run non-interactively or interactively. It will run non-interactively if the user specifies on the command line the name of a map containing hue values (<b>hue</b>), and the name(s) of map(s) containing intensity values (<b>intensity</b>) and/or saturation values (<b>saturation</b>). The resulting image will be displayed in the active display frame on the graphics monitor.</p>
<p>Alternately, the user can run the program interactively by typing <b>d.his</b> without naming parameter values on the command line. In this case, the program will prompt the user for parameter values using the standard GRASS GUI interface.</p>
<p>While any raster map layer can be used to represent the hue information, map layers with a few very distinct colors work best. Only raster map layers representing continuously varying data like elevation, aspect, weights, intensities, or amounts can suitably be used to provide intensity and saturation information.</p>
<p>For example, a visually pleasing image can be made by using a watershed map for the <i>hue</i> factor, an aspect map for the <i>intensity</i> factor, and an elevation map for <i>saturation</i>. (The user may wish to leave out the elevation information for a first try.) Ideally, the resulting image should resemble the view from an aircraft looking at a terrain on a sunny day with a bit of haze in the valleys.</p>
<p>The <b>brighten</b> option does not truly represent a percentage, but calling it that makes the option easy to understand, and it sounds better than <i>Normalized Scaling Factor</i>.</p> <h2>THE PROCESS</h2>
<p>Each map cell is processed individually. First, the working color is set to the color of the corresponding cell in the map layer chosen to represent <i>hue</i>. Second, this color is multiplied by the <i>red</i> intensity of that cell in the <i>intensity</i> map layer. This map layer should have an appropriate gray-scale color table associated with it. You can ensure this by using the color manipulation capabilities of <i>r.colors</i>. Finally, the color is made somewhat gray-based on the <i>red</i> intensity of that cell in the <i>saturation</i> map layer. Again, this map layer should have a gray-scale color table associated with it.</p> <h2>NOTES</h2>
<p>The name is misleading. The actual conversion used is <br/>
</p>
<pre>  H.i.s + G.(1-s)
where
  H   is the R,G,B color from the hue map
  i   is the red value from the intensity map
  s   is the red value from the saturation map
  G   is 50% gray (R = G = B = 0.5)
</pre>
<p>Either (but not both) of the intensity or the saturation map layers may be omitted. This means that it is possible to produce output images that represent combinations of <i>his, hi,</i> or <i>hs</i>.</p>
<p>Users wishing to store the result in new raster map layers instead of displaying it on the monitor should use the command <i>r.his</i>.</p> <h2>EXAMPLE</h2>
<pre>g.region raster=elevation
r.relief input=elevation output=elevation_shaded_relief
d.mon wx0
d.his hue=elevation intensity=elevation_shaded_relief brighten=50
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.colortable,</i> <i>d.frame,</i> <i>d.rgb,</i> <i>d.shade,</i> <i>r.colors,</i> <i>r.his,</i> <i>i.his.rgb,</i> <i>i.rgb.his</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.his source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
