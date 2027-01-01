---
title: "r.his(1)"
name: "r-his"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-his/"
description: "r.his – Generates red, green and blue (RGB) raster map layers combining hue, intensity and saturation (HIS) values from user-specified input raster map layers."
---

<p><i></i><b>r.his</b> - Generates red, green and blue (RGB) raster map layers combining hue, intensity and saturation (HIS) values from user-specified input raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, color transformation, RGB, HIS, IHS</p> <h2>SYNOPSIS</h2>
<p>r.his r.his --help r.his [-c] hue=string [intensity=string] [saturation=string] red=string green=string blue=string [bgcolor=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Use colors from color tables for NULL values</dd> 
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
<dt><b>hue</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of layer to be used for hue</dd> 
<dt><b>intensity</b>=<i>string</i></dt> 
<dd>Name of layer to be used for intensity</dd> 
<dt><b>saturation</b>=<i>string</i></dt> 
<dd>Name of layer to be used for saturation</dd> 
<dt><b>red</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of output layer to be used for red</dd> 
<dt><b>green</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of output layer to be used for green</dd> 
<dt><b>blue</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of output layer to be used for blue</dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Color to use instead of NULL values <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot;</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>HIS</i> stands for hue, intensity, and saturation. <i>r.his</i> produces red, green and blue raster map layers providing a visually pleasing combination of hue, intensity, and saturation values from two or three user-specified raster map layers.</p>
<p>The human brain automatically interprets the vast amount of visual information available according to basic rules. Color, or <i>hue</i>, is used to categorize objects. Shading, or <i>intensity</i>, is interpreted as three-dimensional texturing. Finally, the degree of haziness, or <i>saturation</i>, is associated with distance or depth. This program allows data from up to three raster map layers to be combined into a color image (in the form of separate red, green and blue raster map layers) which retains the original information in terms of <i>hue</i>, <i>intensity</i>, and <i>saturation</i>.</p>
<p>While any raster map layer can be used to represent the hue information, map layers with a few very distinct colors work best. Only raster map layers representing continuously varying data like elevation, aspect, weights, intensities, or amounts can suitably be used to provide intensity and saturation information.</p>
<p>For example, a visually pleasing image can be made by using a watershed map for the <i>hue</i> factor, an aspect map for the <i>intensity</i> factor, and an elevation map for <i>saturation</i>. (The user may wish to leave out the elevation information for a first try.) Ideally, the resulting image should resemble the view from an aircraft looking at a terrain on a sunny day with a bit of haze in the valleys.</p> <h3>The Process</h3>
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
<p>Either (but not both) of the intensity or the saturation map layers may be omitted. This means that it is possible to produce output images that represent combinations of <i>his, hi,</i> or <i>hs</i>. The separate <i>red</i>, <i>green</i> and <i>blue</i> maps can be displayed on the graphics monitor using <i>d.rgb</i>, or combined into a composite RGB layer using <i>r.composite</i>. Users wishing to simply display an <i>his</i> composite image without actually generating any layers should use the program <i>d.his</i>.</p> <h2>EXAMPLES</h2>
<p>Recreate the following example for <i>d.his</i> using <i>r.his</i>. First, create shaded relief and show it. <br/>
</p>
<pre>g.region raster=elevation
r.relief input=elevation output=elevation_shaded_relief
d.mon wx0
d.his hue=elevation intensity=elevation_shaded_relief brighten=50
</pre>
<p>Second, compute lighter version of color of shaded relief. Then convert from HIS model to RGB and show the result. <br/>
</p>
<pre>r.mapcalc &quot;elevation_shaded_relief_bright_50 = #elevation_shaded_relief * 1.5&quot;
r.colors elevation_shaded_relief_bright_50 color=grey255
r.his hue=elevation intensity=elevation_shaded_relief_bright_50 \
      red=shadedmap_r green=shadedmap_g blue=shadedmap_b
d.mon wx1
d.rgb red=shadedmap_r green=shadedmap_g blue=shadedmap_b
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.his,</i> <i>d.colortable,</i> <i>d.rgb,</i> <i>r.blend,</i> <i>r.colors,</i> <i>r.composite,</i> <i>r.mapcalc,</i> <i>r.shade,</i> <i>i.his.rgb,</i> <i>i.rgb.his</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements (based upon <i>d.his</i>)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.his source code (history)</p>
<p>Latest change: Saturday Apr 19 17:44:03 2025 in commit: 24d74415758cba0ffef1c1b6f75e21dd5d2a2993</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
