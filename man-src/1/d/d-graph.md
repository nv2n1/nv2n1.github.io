---
title: "d.graph(1)"
name: "d-graph"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-graph/"
description: "d.graph – Program for generating and displaying simple graphics on the display monitor."
---

<p><i></i><b>d.graph</b> - Program for generating and displaying simple graphics on the display monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography</p> <h2>SYNOPSIS</h2>
<p>d.graph d.graph --help d.graph [-m] [input=name] [color=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Coordinates are given in map units</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of file containing graphics commands, if not given reads from standard input</dd> 
<dt><b>color</b>=<i>string</i></dt> 
<dd>Color to draw with, either a standard GRASS color or R:G:B triplet <br/> Default: <i>black</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.graph</i> draws graphics that are described either from standard input (default), or within a file (if an <b>input</b> file name is identified on the command line). If graphics commands are entered from standard input, a <i>CTRL-d</i> is used to signal the end of input to <i>d.graph</i>. Coordinates are given either as a percentage of frame height and width (default) or in geographic coordinates (with the <b>-m</b> flag).</p>
<p>The program can be run interactively or non-interactively. The user can run the program completely non-interactively by specifying the name of a graphics file containing the <i>d.graph</i> graphics commands. If run non-interactively the <i>d.graph</i> command is saved to the display’s dedraw history. The user can also elect to run the program partially interactively, by specifying any/all of the parameters <i>except</i> the graphics file <b>input=</b><i>name</i> parameter on the command line. In this case, <i>d.graph</i> will expect the user to input <i>d.graph</i> graphics commands from standard input (i.e., the keyboard) and will (silently) prompt the user for these graphics commands.</p>
<p>Alternately, the user can simply type <b>d.graph</b> on the command line, and be prompted for the values of all parameters. In this case, the user is presented with the standard GRASS GUI interface.</p>
<p>The default coordinate system used is 0-100 percent of the active frame in x and similarly 0-100 in y, regardless of the graphics monitor display frame size and aspect. The (0,0) location is the lower left corner of the active graphics monitor display frame. All values may be floating point. If the <b>-m</b> flag is given, geographic coordinates will be used instead.</p> <h2>COMMANDS</h2>
<p>The graphics language is simple, and uses the following commands: <br/> [ # | move | draw | polygon | polyline | color | text | size | symbol | rotation | icon | width ]</p>
<dl> 
<dt><b>#</b> <i>comment</i></dt> 
<dd>A line of comment which is ignored in the processing.</dd> 
<dt><b>move</b> <i>xpos ypos</i></dt> 
<dd>The current location is updated to <i>xpos ypos</i>. Unless the <b>-m</b> flag is used, values are stated as a percent of the active display frame’s horizontal (<i>xpos</i>) and vertical (<i>ypos</i>) size, and may be floating point values. Values are between 0-100. <b>Note.</b> A space must separate <i>xpos</i> and <i>ypos</i>.</dd> 
<dt><b>draw</b> <i>xpos ypos</i></dt> 
<dd>A line is drawn in the current color from the current location to the new location <i>xpos ypos</i>, which then becomes the current location. Unless the <b>-m</b> flag is used, values are stated as a percent of the active display frame’s horizontal (<i>xpos</i>) and vertical (<i>ypos</i>) size, and may be floating point values. Values are between 0-100. <b>Note.</b> A space must separate <i>xpos</i> and <i>ypos</i>.</dd> 
<dt><b>polygon</b>   <i> xpos ypos</i>   <i> xpos ypos</i>   ...</dt> 
<dd>The coordinates appearing beneath the word <i>polygon</i>, one pair per line, circumscribe a polygon that is to be filled with the current color.</dd> 
<dt><b>polyline</b>   <i> xpos ypos</i>   <i> xpos ypos</i>   ...</dt> 
<dd>The coordinates appearing beneath the word <i>polyline</i>, one pair per line, circumscribe a polygon that is not to be filled with color.</dd> 
<dt><b>color</b> <i>color</i></dt> 
<dd>Sets the current color to that stated; subsequent graphics will be drawn in the stated color, until the current color is set to a different color. Options are <i>red</i>, <i>orange</i>, <i>yellow</i>, <i>green</i>, <i>blue</i>, <i>indigo</i>, <i>violet</i>, <i>brown</i>, <i>magenta</i>, <i>gray</i>, <i>white</i>, <i>black</i>, an R:G:B triplet (separated by colons), or the word &quot;none&quot; (draws in the default background color).</dd> 
<dt><b>text</b> <i>line-of-text</i></dt> 
<dd>The stated text is drawn at the current location using the current color, and the new current location is then positioned at the end of the text string.</dd> 
<dt><b>size</b> <i>xper yper</i></dt> 
<dd>Subsequent text will be drawn such that the text is <i>xper</i> percent of the graphics monitor display frame wide and <i>yper</i> percent of the frame high. By default, the text size is set to 5 percent of the active frame’s width and 5 percent of the frame’s height. If only one value is given, then that value will be used for both x and y scaling. <br/> <b>Note.</b> A space must separate <i>xper</i> and <i>yper</i>.</dd> 
<dt><b>symbol</b> <i>type size xper yper [line_color [fill_color]]</i></dt> 
<dd>A symbol is drawn at the given size on the display monitor. The <i>xper</i> and <i>yper</i> options define the center of the icon and are given as a percentage of the display frame (0,0 is lower left). The symbol can be any of those stored in $GISBASE/etc/symbol/ (e.g. <i>basic/circle</i>) or stored in the user’s mapset directory in the form $MAPSET/symbol/<i>type/name</i>. The colors may be either a standard color name, an R:G:B triplet, or &quot;none&quot;. If using an R:G:B triplet, each color value can range from 0-255. If not specified the default <i>line_color</i> is black and the default <i>fill_color</i> is grey.</dd> 
<dt><b>rotation</b> <i>angle</i></dt> 
<dd>Subsequent text and symbols will be drawn such that they are rotated <i>angle</i> degrees counter-clockwise from east.</dd> 
<dt><b>icon</b> <i>type size x y</i></dt> 
<dd>Draws an icon of types <i>o</i>, <i>x</i>, or <i>+</i> with specified <i>size</i> (in %) at location <i>x,y</i>. Note: type <i>o</i> designates a square.</dd> 
<dt><b>width</b> <i>value</i></dt> 
<dd>Subsequent lines (including non-FreeType text) will be drawn with the given pixel thickness. <br/> The default value is 0.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For an example use of <i>d.graph</i>, examine the contents of the command file <i>grass_logo.txt</i> located in the <i>d.graph</i> source code directory. It will draw the CERL GRASS logo using the <i>d.graph</i> graphing commands stored in the file. Note that the coordinates in the <i>grass_logo.txt</i> file were taken directly off an image drawn by hand on graph paper.</p>
<p>A dynamic example can be found in the <i>d.polar</i> shell script.</p> <h3>Draw a &quot;star&quot; symbol at a given map coordinate</h3>
<pre>echo &quot;symbol basic/star 20 2264417 5413182 black red&quot; | d.graph -m
</pre> <h3>Split the screen into quadrants:</h3>
<pre>d.frame -s full_screen
d.graph &lt;&lt; EOF
  color 80:80:120
  polygon
   0 49.75
   0 50.25
   100 50.25
   100 49.75
  polygon
   49.85 0
   50.15 0
   50.15 100
   49.85 100
EOF
</pre> <h2>NOTES</h2>
<p><i>d.graph</i> remembers the last screen location (<i>xpos ypos</i>) to which the user moved, even after the user erases the display frame. If the user runs <i>d.graph</i> repeatedly, and wishes to start anew with the default (xpos ypos) screen location, the user should <i>clear</i> the display frame between runs of <i>d.graph</i>.</p> <h2>LIMITATIONS</h2>
<p>There are no automated ways of generating graphic images. It is anticipated that GRASS user sites will write programs to convert output from a resident graphics editor into GRASS <i>d.graph</i> format. (e.g. EPS -&gt; <i>d.graph</i>, perhaps with the help of a pstoedit plugin)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.font,</i> <i>d.labels,</i> <i>d.polar,</i> <i>d.text,</i> <i>d.where</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.graph source code (history)</p>
<p>Latest change: Tuesday Feb 18 17:20:26 2025 in commit: 688e625e7db3be9a465ce99ba25f36d2ebdd5aeb</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
