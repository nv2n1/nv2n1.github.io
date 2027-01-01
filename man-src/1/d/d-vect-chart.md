---
title: "d.vect.chart(1)"
name: "d-vect-chart"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-vect-chart/"
description: "d.vect.chart – Displays charts of vector data in the active frame on the graphics monitor."
---

<p><i></i><b>d.vect.chart</b> - Displays charts of vector data in the active frame on the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography, chart maps</p> <h2>SYNOPSIS</h2>
<p>d.vect.chart d.vect.chart --help d.vect.chart [-clns3] map=name [type=string[,string,...]] [layer=string] [chart_type=string] columns=name[,name,...] [size_column=name] [size=integer] [scale=float] [outline_color=name] [colors=name[,name,...]] [max_ref=float[,float,...]] [legend_title=string] [legend_symbol_size=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Center the bar chart around a data point</dd> 
<dt><b>-l</b></dt> 
<dd>Create legend information and send to stdout</dd> 
<dt><b>-n</b></dt> 
<dd>Do not draw map, only output the legend information</dd> 
<dt><b>-s</b></dt> 
<dd>Do not show this layer in vector legend</dd> 
<dt><b>-3</b></dt> 
<dd>Create 3D charts</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>chart_type</b>=<i>string</i></dt> 
<dd>Chart type <br/> Options: <i>pie, bar</i> <br/> Default: <i>pie</i></dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Attribute columns containing data</dd> 
<dt><b>size_column</b>=<i>name</i></dt> 
<dd>Column used for pie chart size</dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Size of chart (diameter for pie, total width for bar) <br/> Default: <i>40</i></dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale for size (to get size in pixels) <br/> Default: <i>1</i></dd> 
<dt><b>outline_color</b>=<i>name</i></dt> 
<dd>Outline color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>colors</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Colors used to fill charts <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>max_ref</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Maximum value used for bar plot reference</dd> 
<dt><b>legend_title</b>=<i>string</i></dt> 
<dd>Legend title</dd> 
<dt><b>legend_symbol_size</b>=<i>integer</i></dt> 
<dd>Legend symbol size <br/> Default: <i>20</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.vect.chart</i> displays charts for GRASS vector data in the active frame on the graphics monitor.</p> <h2>NOTES</h2>
<p>The charts are positioned as follows:</p> <ul> <li>vector points: on point position,</li> <li>vector lines: on line centers,</li> <li>vector areas: on area centroids.</li>
</ul><p>Bar charts are placed with their lower edge starting from the y-coordinate of the feature being symbolized, and centered with respect to the x-coordinate. The <b>-c</b> flag can be used to center the bar chart in both x and y directions.</p><p>The ’sizecol’ parameter is proportionate to the radius.</p>
<p>The optional <b>max_ref</b> parameter accepts a list of values that represent the maximum value for each column listed in the values for the parameter <b>columns</b>. These values are used to create a framed bar plot if <b>chart_type</b> is <i>bar</i> (See Example 2).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Pie-charts of monthly winter precipitation (North Carolina sample dataset): <br/>
</p>
<pre>g.region vector=nc_state -p
d.vect nc_state
d.vect.chart precip_30ynormals chart_type=pie columns=nov,dec,jan,feb -l
# show pie chart as 3D
d.erase
d.vect nc_state
d.vect.chart precip_30ynormals chart_type=pie columns=nov,dec,jan,feb -l -3
</pre><p>2D pie-chart of monthly winter precipitation in North Carolina</p>
<p>3D pie-chart of monthly winter precipitation in North Carolina</p> <h3>Example 2</h3>
<p>Bar-chart of different census map values: <br/>
</p>
<pre>d.vect.chart map=vectmap columns=cens51,cens61,cens71,cens81 chart_type=bar
</pre> <h3>Example 3</h3>
<p>Creation of framed bar charts of an erodibiliy index from the Spearfish sample dataset: <br/>
</p>
<pre>g.region raster=erode.index -p
r.to.vect -s input=erode.index output=erode_index type=area
v.extract input=erode_index output=erode_index_ctrds type=centroid
d.rast aspect
d.vect.chart map=erode_index_ctrds chart_type=bar columns=cat \
             size=10 max_ref=12 scale=0.05 colors=yellow
d.vect erode_index_ctrds icon=basic/circle fcol=black col=black size=5
</pre><p>Bar charts of an erodibiliy index (spatial subset)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.erase,</i> <i>d.vect,</i> <i>d.vect.thematic,</i> <i>d.what.vect,</i> <i>d.rast</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: d.vect.chart source code (history)</p>
<p>Latest change: Friday Jan 30 10:35:22 2026 in commit: ad41fefc6cca34964bc4d1057a72aa32b91780bc</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
