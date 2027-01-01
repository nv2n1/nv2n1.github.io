---
title: "d.legend(1)"
name: "d-legend"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-legend/"
description: "d.legend – Displays a legend for a 2D or 3D raster map in the active frame of the graphics monitor."
---

<p><i></i><b>d.legend</b> - Displays a legend for a 2D or 3D raster map in the active frame of the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography, legend</p> <h2>SYNOPSIS</h2>
<p>d.legend d.legend --help d.legend [-vctnsfdbl] [raster=name] [raster_3d=name] [title=string] [title_fontsize=float] [lines=integer] [thin=integer] [units=string] [labelnum=integer] [label_values=float[,float,...]] [label_step=float] [digits=integer] [at=bottom,top,left,right] [use=float[,float,...]] [range=min,max] [color=name] [font=string] [fontsize=float] [path=name] [charset=string] [border_color=name] [bgcolor=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-v</b></dt> 
<dd>Do not show category labels</dd> 
<dt><b>-c</b></dt> 
<dd>Do not show category numbers</dd> 
<dt><b>-t</b></dt> 
<dd>Draw legend ticks for labels</dd> 
<dt><b>-n</b></dt> 
<dd>Skip categories with no label</dd> 
<dt><b>-s</b></dt> 
<dd>Draw smooth gradient</dd> 
<dt><b>-f</b></dt> 
<dd>Flip legend</dd> 
<dt><b>-d</b></dt> 
<dd>Add histogram to smoothed legend</dd> 
<dt><b>-b</b></dt> 
<dd>Show background</dd> 
<dt><b>-l</b></dt> 
<dd>Use logarithmic scale</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Name of raster map</dd> 
<dt><b>raster_3d</b>=<i>name</i></dt> 
<dd>Name of 3D raster map</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Legend title</dd> 
<dt><b>title_fontsize</b>=<i>float</i></dt> 
<dd>Title font size <br/> Default: Same as fontsize <br/> Options: <i>1-360</i></dd> 
<dt><b>lines</b>=<i>integer</i></dt> 
<dd>Number of text lines (useful for truncating long legends) <br/> Options: <i>0-1000</i> <br/> Default: <i>0</i></dd> 
<dt><b>thin</b>=<i>integer</i></dt> 
<dd>Thinning factor (thin=10 gives cats 0,10,20...) <br/> Options: <i>1-1000</i> <br/> Default: <i>1</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units to display after labels (e.g. meters)</dd> 
<dt><b>labelnum</b>=<i>integer</i></dt> 
<dd>Number of text labels for smooth gradient legend <br/> Options: <i>2-100</i> <br/> Default: <i>5</i></dd> 
<dt><b>label_values</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Specific values to draw ticks</dd> 
<dt><b>label_step</b>=<i>float</i></dt> 
<dd>Display label every step</dd> 
<dt><b>digits</b>=<i>integer</i></dt> 
<dd>Number of digits after decimal point <br/> Options: <i>0-6</i></dd> 
<dt><b>at</b>=<i>bottom,top,left,right</i></dt> 
<dd>Size and placement as percentage of screen coordinates (0,0 is lower left) <br/> bottom,top,left,right <br/> Options: <i>0-100</i></dd> 
<dt><b>use</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of discrete category numbers/values for legend</dd> 
<dt><b>range</b>=<i>min,max</i></dt> 
<dd>Use a subset of the map range for the legend (min,max)</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>fontsize</b>=<i>float</i></dt> 
<dd>Font size <br/> Default: Auto-scaled <br/> Options: <i>1-360</i></dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to font file</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Text encoding (only applicable to TrueType fonts)</dd> 
<dt><b>border_color</b>=<i>name</i></dt> 
<dd>Border color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>white</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.legend</i> displays a legend for a user-specified raster map or 3D raster map layer in the active frame on the graphics monitor.</p>
<p>The legend’s default size is based on the dimensions of the active frame, specifically its height. <i>d.legend</i> will only obscure those portions of the active frame that directly underlie the legend.</p> <h2>NOTES</h2>
<p>When using the <b>at</b> to size &amp; place the legend, a user may create a horizontal legend by making the box wider than it is tall.</p>
<p>Raster maps based on floating point values will display smoothed, from greatest to smallest value, while categorical raster maps will display in order, from top to bottom. Horizontal legends will always be smoothed. If the box is defined with inverted y-values or an inverted <b>range</b>, the legend will automatically flip. If this is not the desired result, the <b>-f</b> flag may be used to flip it back.</p>
<p>If the user attempts to display a very long legend in a relatively short display frame, the legend may appear in unreadably small text, or even revert to a smooth gradient legend. Use the <b>lines</b>, <b>thin</b>, <b>use</b>, <b>range</b>, and/or <b>-n</b> options to reduce the number of categories to be displayed, or the <b>-s</b> flag to force a smooth gradient legend.</p>
<p>The <b>lines</b> option will display the first number of categories, as defined by <i>value</i>, contained in the raster map. When used with the <b>-n</b> flag, it takes on a new meaning: &quot;up to category #&quot;. When used with both <b>thin</b> and the <b>-n</b> flag, its meaning becomes more obscure. When using <b>lines</b>, auto-scaled text similar to &quot;4 of 16 categories&quot; will be placed at the bottom of the legend.</p>
<p>The <b>thin</b> option sets the thinning factor. For raster maps with a 0th category, <b>thin=</b><i>10</i> gives cats [0,10,20,...]. For raster maps starting at category 1, <b>thin=</b><i>10</i> gives cats [1,11,21,...].</p>
<p>The <b>use</b> option lets the user create a legend made up of arbitrary category values. e.g. <b>use=</b><i>1000,100,10,0,-10,-100,-1000</i></p>
<p>The <b>range</b> option lets the user define the minimum and maximum categories to be used in the legend. It may also be used to define the limits of a smooth gradient legend created from a raster containing floating point values. Note the color scale will remain faithful to the category values as defined with <i>r.colors</i>, and the <b>range</b> may be extended to the limits defined by the <i>r.colors</i> color map.</p>
<p>The flag <b>-n</b> is useful for categorial maps, as it suppresses the drawing of non-existing categories (otherwise the full range is shown).</p>
<p>Vertical legends produced with <i>d.legend</i> will place text labels to the right of the legend box, horizontal legends will place text below. This text will be auto-scaled to fit within the frame, reducing the size of the legend if necessary. Legends positioned with the <b>at</b> option will not auto-scale text, in order to provide more control to the user. Smaller text may be obtained in this case by reducing the height of the box or by using the <b>fontsize</b> option. The <b>-c</b> and <b>-v</b> flags may be used to suppress the display of category numbers and labels respectively, or used together to suppress all text of categorial raster maps.</p>
<p>The text produced from floating-point raster maps will automatically create output with a meaningful number of significant digits. For very small values, numbers will be expressed in scientific notation, e.g. &quot;1.7e-9&quot;. Option <b>digits</b> can be used to determine how many digits after decimal point will be displayed.</p>
<p>When the <b>-d</b> flag is used to display a histogram distribution along side the smoothed gradient legend, note that the statistics are calculated on the <i>current computational region</i> settings set by <i>g.region</i>. The default <b>range</b> however covers the entire natural bounds of the input map. If the histogram appears empty, check your region settings.</p>
<p>If the raster map’s <i>units</i> metadata has been set with the <i>r.support</i> module then it will be displayed along side the legend.</p>
<p>The option <b>title</b> will display the custom title at the top of the legend. In case of vertical legend the title is aligned to the left edge of legend, in case of horizontal legend the title is aligned to the center. <b>title_fontsize</b> can be used to set the size of legend title. By default the legend title font size is the same as labels font size.</p>
<p>There are different options to customize displayed labels. The <b>labelnum</b> set the number of labels which are displayed in regular intervals. The <b>label_values</b> will specify the values where the labels will be displayed. The <b>label_step</b> will display labels at values which are divisible by this value.</p>
<p>The flag <b>-t</b> will show ticks at labels.</p>
<p>The flag <b>-b</b> will show the background. Options <b>bgcolor</b> and <b>border_color</b> can be used to choose the color of border and background fill.</p>
<p>The flag <b>-l</b> will switch to logarithmic scale. In case this flag is used, the provided step in <b>label_step</b> is interpreted in the logarithmic space.</p> <h2>EXAMPLE</h2>
<p>Displaying the legend along with a histogram (North Carolina Sample dataset): <br/>
</p>
<pre>g.region raster=elevation -p
d.rast elevation
d.legend -d elevation
</pre>
<p>Displaying the legend with custom labels and background: <br/>
</p>
<pre>g.region raster=elevation -p
d.rast elevation
d.legend raster=elevation -t label_step=20 label_values=108 title=Legend -b bgcolor=255:255:204 border_color=gray
</pre>
<p>Displaying the legend with logarithmic scale: <br/>
</p>
<pre>g.region raster=elevation -p
r.watershed -a elevation=elevation threshold=1000 accumulation=flowacc
d.rast flowacc
d.legend raster=flowacc -t -l label_step=1
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.barscale,</i> <i>d.colortable,</i> <i>d.font,</i> <i>d.grid,</i> <i>d.rast,</i> <i>d.rast.leg,</i> <i>d.text,</i> <i>d.vect.thematic,</i> <i>r.reclass,</i> <i>r.stats,</i> <i>r3.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Bill Brown, U.S. Army Construction Engineering Research Laboratories <br/> Late 2002: Rewrite of much of the code. Hamish Bowman, Otago University, New Zealand <br/> Additional improvements from various authors</p> <h2>SOURCE CODE</h2>
<p>Available at: d.legend source code (history)</p>
<p>Latest change: Tuesday Jun 24 05:57:51 2025 in commit: 801e552cdaf8ef40f8760dbbcc5a4a5b83b14d40</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
