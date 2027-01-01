---
title: "v.label(1)"
name: "v-label"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-label/"
description: "v.label – Creates paint labels for a vector map from attached attributes."
---

<p><i></i><b>v.label</b> - Creates paint labels for a vector map from attached attributes.</p> <h2>KEYWORDS</h2>
<p>vector, paint labels</p> <h2>SYNOPSIS</h2>
<p>v.label v.label --help v.label [-ac] [labels=name] map=name column=name [type=string[,string,...]] [layer=string] [where=sql_query] [xoffset=float] [yoffset=float] [reference=string[,string,...]] [font=string] [size=float] [space=float] [fontsize=integer] [color=name] [rotation=angle] [width=float] [highlight_color=name] [highlight_width=float] [bgcolor=name] [border=name] [opaque=yes|no] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Rotate labels to align with lines</dd> 
<dt><b>-c</b></dt> 
<dd>Curl labels along lines</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>labels</b>=<i>name</i></dt> 
<dd>Name for new paint-label file <br/> If not given the name of the input map is used</dd> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be used for labels</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>xoffset</b>=<i>float</i></dt> 
<dd>Offset label in x-direction <br/> Default: <i>0</i></dd> 
<dt><b>yoffset</b>=<i>float</i></dt> 
<dd>Offset label in y-direction <br/> Default: <i>0</i></dd> 
<dt><b>reference</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Reference position <br/> Options: <i>center, left, right, upper, lower</i> <br/> Default: <i>center</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name <br/> Default: <i>standard</i></dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Label size (in map-units) <br/> Default: <i>100</i></dd> 
<dt><b>space</b>=<i>float</i></dt> 
<dd>Space between letters for curled labels (in map-units)</dd> 
<dt><b>fontsize</b>=<i>integer</i></dt> 
<dd>Label size (in points) <br/> Options: <i>1-1000</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>rotation</b>=<i>angle</i></dt> 
<dd>Rotation angle in degrees (counter-clockwise) <br/> Options: <i>0-360</i> <br/> Default: <i>0</i></dd> 
<dt><b>width</b>=<i>float</i></dt> 
<dd>Border width <br/> Options: <i>0-25</i> <br/> Default: <i>1</i></dd> 
<dt><b>highlight_color</b>=<i>name</i></dt> 
<dd>Highlight color for text <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>highlight_width</b>=<i>float</i></dt> 
<dd>Width of highlight coloring <br/> Default: <i>0</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>border</b>=<i>name</i></dt> 
<dd>Border color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>opaque</b>=<i>yes|no</i></dt> 
<dd>Opaque to vector (only relevant if background color is selected) <br/> Options: <i>yes, no</i> <br/> Default: <i>yes</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.label</i> makes a label-file from a GRASS vector map with labels created from attributes in the attached table. If no label file name is given, the name of the source map is used.</p> <h2>NOTES</h2>
<p>If the <i>fontsize</i> option is given then the <i>space</i> option is determined automatically <i>from the current display window</i>, otherwise the <i>space</i> option should be set roughly the same as the <i>size</i> option.</p>
<p>A description of the labels file follows.</p>
<p>The file is located in $MAPSET/paint/labels/. The file is a plain-text ASCII file containing the following fields:</p> <h3>Caution: The following information may be incomplete, out of date, and wrong!</h3>
<p>The label information that must be provided in the <i>labels</i> file is:</p>
<dl> 
<dt><b>TEXT</b>: </dt> 
<dd>Lines in multiple line labels will appear one above the next. More than one line of text can be specified by notating the end of a line with a ’<b>\n</b>’. <br/> (e.g. SPEARFISH<b>\n</b>SOUTH DAKOTA).</dd> 
<dt><b>LOCATION</b>: </dt> 
<dd>Determines where the text will be located on the image. The user specifies the easting and northing, and (optionally) specifies a vertical and horizontal offset from the specified easting/northing. These offsets are provided to allow finer placement of labels and are measured in local pixels. Thus in <i>d.labels</i> the offset is measured in screen pixels, and in <i>ps.map</i> the offset is measured in PostScript points (i.e. 1/72&quot; steps).</dd> 
<dt><b>PLACEMENT</b>: </dt> 
<dd>Determines which part of the label to which the location refers. If placement is unspecified, the label is centered (<i>center</i>), by default. Label placement may be specified as: <br/> <pre>    lower left    (lower left corner of the text)
    lower right    (lower right corner of the text)
    lower center    (bottom center of the text)
    upper left    (upper left corner of the text)
    upper right    (upper right corner of the text)
    upper center    (top center of the text)
    center    (center of the text)
    </pre> </dd> 
<dt><b>FONT</b>: </dt> 
<dd>This specifies the font to use.</dd>
</dl>
<p>The following fonts are available for use with <i>d.labels</i>:</p>

<pre>  cyrilc gothgbt gothgrt gothitt greekc greekcs greekp greeks
  italicc italiccs italict romanc romancs romand romans romant
  scriptc scripts
</pre>
<p>Alternatively the path to a FreeType (.ttf) font may be given. (for <i>d.labels</i> only)</p>
<p>The word <i>standard</i> can be used to specify the default font (which is <i>romans</i>).</p>
<p>Note <i>ps.map</i> can override this setting to use other fonts. Its default font is Helvetica.</p>
<dl> 
<dt><b>TEXT SIZE</b>: </dt> 
<dd>This determines the size of the letters. The <i>size</i> specifies the vertical height of the letters in meters on the ground. Thus text will grow or shrink depending on the scale at which the map is drawn. Alternatively <i>fontsize</i> can set the font size in normal font points.</dd> 
<dt><b>TEXT COLOR</b>: </dt> 
<dd>This selects the text color. If unspecified, the label’s text is drawn in <i>black</i>, by default. The text color can be specified in one of several ways:</dd> 
<dt><b>1</b></dt> 
<dd>By color name: <br/> aqua black blue brown cyan gray green grey indigo magenta orange purple red violet white yellow</dd> 
<dt><b>2</b></dt> 
<dd>As red, green, blue component values. (0-255) <br/> for example: 128:100:200</dd> 
<dt><b>3</b></dt> 
<dd>Specify &quot;none&quot; to suppress the lettering.</dd> 
<dt><b>WIDTH</b>: </dt> 
<dd>This determines the line thickness of the border box. <br/> The maximum value is 25.0.</dd> 
<dt><b>HIGHLIGHT COLOR</b>: </dt> 
<dd>The text can be highlighted in another color so that it appears to be in two colors. The text is drawn first in this color at a wider line width, and then redrawn in the text color at the regular line width. No highlight color (&quot;none&quot;) is used by default, if unspecified by the user. To specify use of no highlight color, specify &quot;none&quot;. (See TEXT COLOR above for a list of permissible color names.)</dd> 
<dt><b>HIGHLIGHT WIDTH</b>: </dt> 
<dd>Specifies how far from the text lines (in units of pixels) the highlight color should extend. The default highlight width is set to <i>0</i> (i.e., no highlight color).</dd> 
<dt><b>BACKGROUND COLOR</b>: </dt> 
<dd>Text may be boxed in a solid color by specifying a background color. Specify &quot;none&quot; for no background. The default background color setting, if unspecified by the user, is <i>white</i>. (See TEXT COLOR above for a list of permissible color names.)</dd> 
<dt><b>BORDER COLOR</b>: </dt> 
<dd>Select a color for the border around the background. Specify &quot;none&quot; to suppress the border. The default border color used, if unspecified, is <i>black</i>. (See TEXT COLOR above for a list of permissible color names.)</dd> 
<dt><b>OPAQUE TO VECTORS</b>: </dt> 
<dd><i>yes|no</i>. This field only has meaning if a background color is selected. <i>yes</i> will prevent vector lines from entering the background. <i>no</i> will allow vector lines to enter the background. The default setting, if unspecified by the user, is <i>yes</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Spearfish example with TrueType font (path may differ): <br/>
</p>
<pre>v.label -a map=roads column=label labels=lroads \
        font=/usr/X11R6/lib/X11/fonts/TTF/luximri.ttf
d.vect roads
d.labels lroads
</pre>
<p>Since the label files are simple text files, you can merge them together if you like. For example if you set the label colors based on database attributes using multiple runs with the <b>where</b> option. This example uses the standard UNIX cat program. <br/>
</p>
<pre>cd $MAPSET/paint/labels/
cat file1 file2 file3 file4 &gt; file_all
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.labels,</i> <i>ps.map</i> <i></i></p> <h2>AUTHORS</h2>
<p>Philip Verhagen (original s.label) <br/> Radim Blazek (GRASS 6 port) <br/> Hamish Bowman (enhancements)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.label source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
