---
title: "d.legend.vect(1)"
name: "d-legend-vect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-legend-vect/"
description: "d.legend.vect – Displays a vector legend in the active graphics frame."
---

<p><i></i><b>d.legend.vect</b> - Displays a vector legend in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, cartography, vector, legend</p> <h2>SYNOPSIS</h2>
<p>d.legend.vect d.legend.vect --help d.legend.vect [-b] [at=left,top] [columns=integer] [title=string] [symbol_size=integer] [border_color=name] [bgcolor=name] [border_width=integer] [font=string] [fontsize=float] [title_font=string] [title_fontsize=float] [sub_font=string] [sub_fontsize=float] [fontcolor=name] [separator=character] [input=name] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Display legend background</dd> 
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
<dt><b>at</b>=<i>left,top</i></dt> 
<dd>Screen position of legend to be drawn (percentage, [0,0] is lower left) <br/> Options: <i>0-100</i> <br/> Default: <i>10,40</i></dd> 
<dt><b>columns</b>=<i>integer</i></dt> 
<dd>Number of legend columns <br/> Default: <i>1</i></dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Legend title</dd> 
<dt><b>symbol_size</b>=<i>integer</i></dt> 
<dd>Symbol size <br/> Default: <i>20</i></dd> 
<dt><b>border_color</b>=<i>name</i></dt> 
<dd>Border color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>white</i></dd> 
<dt><b>border_width</b>=<i>integer</i></dt> 
<dd>Background border width <br/> Default: <i>2</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>fontsize</b>=<i>float</i></dt> 
<dd>Font size <br/> Default: 12 <br/> Options: <i>1-360</i></dd> 
<dt><b>title_font</b>=<i>string</i></dt> 
<dd>Title font name</dd> 
<dt><b>title_fontsize</b>=<i>float</i></dt> 
<dd>Title font size <br/> Default: 18 <br/> Options: <i>1-360</i></dd> 
<dt><b>sub_font</b>=<i>string</i></dt> 
<dd>Subtitle font name</dd> 
<dt><b>sub_fontsize</b>=<i>float</i></dt> 
<dd>Subtitle font size <br/> Default: 14 <br/> Options: <i>1-360</i></dd> 
<dt><b>fontcolor</b>=<i>name</i></dt> 
<dd>Font color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for input file <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Input legend file <br/> Path to legend file</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Output csv file <br/> Path to output file or ’-’ for standard output</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.legend.vect</i> draws vector legend of currently displayed vector maps.</p>
<p>Parameter <b>at</b> defines the screen position of upper-left legend corner. Parameter <b>columns</b> defines the number of legend columns. User can specify a title of the legend using parameter <b>title</b>. The font of the title can be changed with <b>title_font</b>, <b>title_fontsize</b>. Flag <b>-b</b> is used to draw background of specified color (<b>bgcolor</b>), border color and border width (<b>border_color</b> and <b>border_width</b>). Parameter <b>symbol_size</b> defines the size of line and area symbols. The size of point symbols is based on currently set symbology of vector maps using <i>d.vect</i> or <i>d.vect.thematic</i>.</p>
<p>Module <i>d.vect.legend</i> supports subtitles (see section Notes). Their font and font size can be set using parameters <b>sub_font</b> and <b>sub_fontsize</b>.</p> <h3>Changing legend symbols and labels</h3>
<p>Symbols for vector areas and lines, and labels for individual vector labels can be changed in the symbology setting of each vector map in <i>d.vect</i> or <i>d.vect.thematic</i> module (in Legend tab). Use its parameters <b>icon_area</b> and <b>icon_line</b> to pick from available symbols. By using parameter <b>legend_label</b> of <i>d.vect</i> module, users can change the default label, which is the map name.</p> <h3>Modifying the order of legend entries and omitting certain vector maps</h3>
<p>from legend Modules <i>d.vect</i> and <i>d.vect.thematic</i> have a flag <b>-s</b> which removes the particular vector or thematic vector from vector legend.</p>
<p>The order of entries is defined by the order in Layer Manager (if used in GRASS GUI). If that’s not desired, one can export the legend file into a text file using parameter <b>output</b>, change the order of entries (see section Notes for format description) and then upload the modified file with parameter <b>input</b>. Parameter <b>output</b> defines path to the file where the internal legend file will be saved to, <b>input</b> defines the input file which the vector legend will be based on (input file must have correct format).</p> <h2>NOTES</h2>
<p>Module <i>d.legend.vect</i> draws vector legend based on legend file defined in shell environment variable GRASS_LEGEND_FILE. This file is automatically created and updated whenever <i>d.vect</i> command is used. User can create custom legend file and then use <i>export GRASS_LEGEND_FILE=path/to/file</i> in shell. GRASS GUI and MONITORS create the legend file automatically. By default the legend file is stored in grassdata/project/mapset/.tmp/user directory (in case of d.mon deeper in /monitor_name directory). <br/>
</p>
<p>Legend file has this format: <br/>
</p>
<pre>label|symbol_name|size|color_type|feature_color|fill_color|line_width|geometry_type|feature_count
</pre><p>Color type can be ’lf’ or ’ps’. Based on color type color columns are interpreted as line color and fill colors (lf), or primary and secondary colors (ps). Module d.vect always uses ’lf’ and d.vect.thematic ’ps’. Here is an example of legend file with subtitles:
</p><pre>Infrastructure||||||||
major roads|legend/line|5|lf|black|200:200:200|2|line|355
bridges|extra/bridge|15|lf|black|black|1|point|10938
Hydrology||||||||
streams|legend/line_crooked|5|lf|30:144:255|200:200:200|3|line|8554
water bodies|legend/area_curved|5|lf|none|30:144:255|1|area|27764
</pre> <h2>EXAMPLES</h2>
<p>Open cairo monitor to render to file: <br/>
</p>
<pre>g.region vector=nc_state
d.mon cairo
d.vect map=nc_state color=26:26:26 fill_color=229:229:229 width=2 legend_label=&quot;state boundaries&quot;
d.vect map=urbanarea color=none fill_color=127:127:127 width=1 legend_label=&quot;urban areas&quot;
d.vect map=railroads color=red width=1
d.vect map=hospitals color=77:77:77 fill_color=0:187:0 width=1 icon=basic/cross3 size=10
d.legend.vect -b at=2,40 title=&quot;Hospitals in North Carolina&quot; symbol_size=26 fontsize=16 title_fontsize=20
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.vect,</i> <i>d.vect.thematic,</i> <i>d.legend</i> <i></i></p>
<p>Check also Python module from AddOns: <i>d.vect.thematic2</i></p> <h2>AUTHORS</h2>
<p>Adam Laza, during GSoC 2016 Mentors: Anna Petrasova, Vaclav Petras, Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: d.legend.vect source code (history)</p>
<p>Latest change: Friday Jan 30 10:35:22 2026 in commit: ad41fefc6cca34964bc4d1057a72aa32b91780bc</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
