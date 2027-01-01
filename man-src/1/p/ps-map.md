---
title: "ps.map(1)"
name: "ps-map"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps-map/"
description: "ps.map – Produces hardcopy PostScript map output."
---

<p><i></i><b>ps.map</b> - Produces hardcopy PostScript map output.</p> <h2>KEYWORDS</h2>
<p>postscript, printing</p> <h2>SYNOPSIS</h2>
<p>ps.map ps.map --help ps.map [-rpeb] input=name output=name [copies=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Rotate plot 90 degrees</dd> 
<dt><b>-p</b></dt> 
<dd>List paper formats (name width height left right top bottom(margin))</dd> 
<dt><b>-e</b></dt> 
<dd>Create EPS (Encapsulated PostScript) instead of PostScript file</dd> 
<dt><b>-b</b></dt> 
<dd>Describe map-box’s position on the page and exit (inches from top-left of paper)</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>File containing mapping instructions <br/> Use ’-’ to enter instructions from keyboard)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for PostScript output file</dd> 
<dt><b>copies</b>=<i>integer</i></dt> 
<dd>Number of copies to print <br/> Options: <i>1-20</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>ps.map</i> is a cartographic mapping program for producing high quality hardcopy maps in PostScript format. Output can include a raster map, any number of vector overlays, text labels, decorations, and other spatial data.</p>
<p>A file of mapping instructions that describes the various spatial and textual information to be printed must be prepared prior to running <i>ps.map</i>.</p> <h2>NOTES</h2>
<p>The order of commands is generally unimportant but may affect how some layers are drawn. For example to plot <b>vpoints</b> above <b>vareas</b> list the <b>vpoints</b> entry first. Raster maps are always drawn first, and only a single raster map (or 3 if part of a RGB group) may be used.</p>
<p>The hash character (’#’) may be used at the beginning of a line to indicate that the line is a comment. Blank lines will also be ignored.</p>
<p>Be aware that some mapping instructions require the <i>end</i> command and some do not. Any instruction that allows subcommands will require it, any instruction that does not allow subcommands will not.</p>
<p>The resolution and extent of raster maps plotted with <i>ps.map</i> are controlled by the current region settings via the g.region module. The output filesize is largely a function of the region resolution, so special care should be taken if working with large raster datasets. For example if the desired output is US-Letter sized paper at 600dpi, with 1&quot; margins and the raster filling the entire page, the usable area on the page will be 6.5&quot; x 9&quot;, which at 600 dots/inch is equivalent to a region of 3900 columns x 5400 rows (see &quot;g.region -p&quot;). Any higher resolution settings will make the output file larger, but with a consumer printer you probably won’t be able to resolve any better detail in the hardcopy.</p>
<p>The user can specify negative or greater than 100 percentage values for positioning several map decorations and embedded EPS-files, to move them outside the current map box region (for example to position a caption, barscale, or legend above or below the map box).</p>
<p>One point (&quot;pixel&quot;) is 1/72 of an inch.</p>
<p>For users wanting to use special characters (such as accented characters) it is important to note that <i>ps.map</i> uses ISO-8859-1 encoding. This means that your instructions file will have to be encoded in this encoding. If you normally work in a different encoding environment (such as UTF-8), you have to transform your file to the ISO-8859-1 encoding, for example by using the iconv utility: <br/>
</p>
<pre>iconv -f UTF-8 -t ISO_8859-1 utf_file &gt; iso_file
</pre> <h2>MAPPING INSTRUCTIONS</h2>
<p>The mapping instructions allow the user to specify various spatial data to be plotted. These instructions are normally prepared in a regular text file using a system editor. Some instructions are single line instructions while others are multiple line. Multiple line instructions consist of the main instruction followed by a subsection of one or more additional instructions and are terminated with an <i>end</i> instruction.</p> <h3>Instruction keywords:</h3>
<p>[ border | colortable | comments | copies | eps | geogrid | greyrast | grid | group | header | labels | line | mapinfo | maploc | maskcolor | outline | paper | point | psfile | raster | read | rectangle | region | rgb | scale | scalebar | setcolor | text | vareas | vlines | vpoints | vlegend | end ]</p> <h3>Common instructions</h3>
<p>Instructions that may be included in the subsection under several different main instructions are:</p>
<dl> 
<dt><b>where</b> <i>x y</i> </dt> 
<dd>The top left corner of the bounding box of the item to be plotted is located <i>x</i> inches from the left edge of the paper and <i>y</i> inches from the top edge of the paper. If <i>x</i> is less than or equal to zero, the default horizontal location is used. If <i>y</i> is less than or equal to zero, the default vertical location is used.</dd> 
<dt><b>font</b> <i>font name</i> </dt> 
<dd>The name of the PostScript font. Fonts present in all PostScript implementations are: Times-Roman, Times-Italic, Times-Bold, Times-BoldItalic, Helvetica, Helvetica-Oblique, Helvetica-Bold, Helvetica-BoldOblique, Courier, Courier-Oblique, Courier-Bold, and Courier-BoldOblique. <br/> The default is Helvetica.</dd> 
<dt><b>fontsize</b> <i>font size</i> </dt> 
<dd>The size of the PostScript font (in 1/72nds of an inch). The default is 10 point.</dd> 
<dt><b>color</b> <i>name</i> </dt> 
<dd>The following colors names are accepted by <i>ps.map</i>: aqua, black, blue, brown, cyan, gray, grey, green, indigo, magenta, orange, purple, red, violet, white, yellow . <br/> For vectors and some plotting commands you can also specify ’none’ or ’R:G:B’ (e.g ’255:0:0’).</dd> 
<dt><b>yes|no</b> </dt> 
<dd>For options that take a yes or no answer, you can simply use the letters &quot;y&quot; or &quot;n&quot;, or type out the full words &quot;Yes&quot; or &quot;No&quot; if you prefer. It is not case-sensitive. Typically the option with have a default answer and you only need to specify one if you wish to override it.</dd>
</dl> <h3>Command usage</h3> <h2>border</h2>
<p>Controls the border which is drawn around the map area. <br/>
</p>
<pre>USAGE:  <b>border</b> [y|n]
    <b>color</b> color
    <b>width</b> #
    <b>end</b>
</pre>
<p>The <b>color</b> may be either a standard GRASS color, a R:G:B triplet, or &quot;none&quot;. The width is specified in points, unless followed by an &quot;i&quot; in which case it is measured in inches. The default is a black border box of width 1 point.</p>
<p>The border can be turned off completely with the &quot;border n&quot; instruction. In this case the <b>end</b> command should not be given as the main command will be treated as a single line instruction.</p>
<p>This example would create a grey border 0.1&quot; wide. <br/>
</p>
<pre>EXAMPLE:
    <b>border</b>
    <b>color</b> grey
    <b>width</b> 0.1i
    <b>end</b>
</pre> <h2>colortable</h2>
<p>Prints the color table legend for the raster map layer anywhere on the page. <br/>
</p>
<pre>USAGE:    <b>colortable</b> [y|n]
    <b>where</b> x y
    <b>raster</b> raster map
    <b>range</b> minimum maximum
    <b>width</b> table width
    <b>height</b> table height (FP legend only)
    <b>cols</b> table columns
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>color</b> text color
    <b>nodata</b> [Y|n]
    <b>tickbar</b> [y|N]
    <b>discrete</b> [y|n]
    <b>end</b>
</pre>
<p>For a categorical (CELL) map the color table will create a legend displaying the colors for each of a raster map’s category values along with its associated category label. For a floating point (FCELL or DCELL) map a continuous gradient legend will be created.</p>
<p>If <b>raster</b> is omitted, the colortable defaults to the previously registered raster layer.</p>
<p>The default location for the colortable is immediately below any other map legend information, starting at the left margin. The default text color is black.</p>
<p>Omitting the <b>colortable</b> instruction would result in no color table. If the colortable is turned off with a &quot;colortable N&quot; instruction the <b>end</b> command should not be given as the main command will be treated as a single line instruction.</p>
<p>See also the vlegend command for creating vector map legends.</p> <h3>Categorical (CELL) Maps</h3>
<p>Adding the <b>nodata N</b> instruction will prevent the &quot;no data&quot; box from being drawn (category based legends only). If you have manually added a &quot;no data&quot; label to the cats/ file it will be shown regardless.</p>
<p><b>Note</b>: Be careful about asking for color tables for integer raster map layers which have many categories, such as elevation. This could result in the printing of an extremely long color table! In this situation it is useful to use the <b>discrete N</b> instruction to force a continuous color gradient legend.</p>
<p>Be aware that the color table only includes categories which have a label. You can use the <i>r.category</i> module to add labels.</p> <h3>Floating point (FCELL and DCELL) Maps</h3>
<p>The legend’s <b>range</b> can be adjusted for floating point rasters, but if set beyond the extent of the map’s range be sure that you have set up color rules with <i>r.colors</i> which cover this range. If the map has been given a data-units label with <i>r.support</i> then this label will be displayed. For floating point legends <b>width</b> is width of color band only. <b>height</b> is used only for floating point legend. A horizontal gradient legend can be achieved by setting the legend width greater than its height. Adding the <b>tickbar Y</b> instruction will change the tick mark style so that ticks are drawn across the color table instead of protruding out to the right (floating point legends only). Adding the <b>discrete Y</b> instruction will command the program to treat the map as a categorical map. In this way the legend can be created with discrete range bands instead of a continuous gradient. You must use the <i>r.category</i> or <i>r.support</i> module to set up the range labels first. <br/>
</p>
<p>This example would print a color table immediately below any other map legend information, starting at the left margin, with 4 columns: <br/>
</p>
<pre>EXAMPLE:
    <b>colortable</b> y
        <b>cols</b> 4
        <b>width</b> 4
        <b>end</b>
</pre> <h2>comments</h2>
<p>Prints comments anywhere on the page. <br/>
</p>
<pre>USAGE:    <b>comments</b> commentfile
    <b>where</b> x y
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>color</b> text color
    <b>end</b>
</pre>
<p>The default location is immediately below the last item item printed, starting at the left margin. The default text color is black.</p>
<p>If you wish to use parentheses spanning multiple lines you will need to quote them with a backslash to prevent the PostScript interpreter from getting confused. e.g. ’<b>\(</b>’ and ’<b>\)</b>’</p>
<p>This example prints in blue whatever is in the file <i>veg.comments</i> starting at 1.5 inches from the left edge of the page and 7.25 inches from the top of the page, using a 15/72 inch Helvetica Bold font. <br/>
</p>
<pre>EXAMPLE:
    <b>raster</b> vegetation
    <b>comments</b> veg.comments
    <b>where</b> 1.5 7.25
    <b>font</b> Helvetica Bold
    <b>fontsize</b> 15
    <b>color</b> blue
    <b>end</b>
</pre><p>Presumably, the file <i>veg.comments</i> contain comments pertaining to the raster map layer <i>vegetation</i>, such as &quot;This map was created by classifying a LANDSAT TM image&quot;.</p><h2>copies</h2>
<p>Specifies the number of copies to be printed. <br/>
</p>
<pre>USAGE:    <b>copies</b> n
</pre>
<p>Each page will be printed n times.</p>
<p>This instruction is identical to the <i>copies</i> command line parameter.</p> <h2>eps</h2>
<p>Places EPS (Encapsulated PostScript) pictures on the output map. <br/>
</p>
<pre>USAGE:    <b>eps</b> east north
    <b>eps</b> x% y%
    <b>epsfile</b> EPS file
    <b>scale</b> #
    <b>rotate</b> #
    <b>masked</b> [y|n]
    <b>end</b>
</pre>
<p>The EPS picture location is entered in the main instruction line by giving either the map coordinates or by using percentages of the geographic region. The EPS picture will be <i>centered</i> at the given position. The user must specify full EPS file path <b>epsfile</b>. The user may also specify the <b>scale</b> of the icon (default is 1.0), the <b>rotate</b> i.e. rotation in degrees (default is 0) and whether the point is to be <b>masked</b> by the current mask. (See manual entry for <i>r.mask</i> for more information on the mask.)</p>
<p>This example would place a EPS file ./epsf/logo.eps at the point (E456000 N7890000). This picture would be rotated 20 degrees clockwise, 3 times bigger than in original file and would not be masked by the current mask. <br/>
</p>
<pre>EXAMPLE:
    <b>eps</b> 456000 7890000
    <b>epsfile</b> ./epsf/logo.eps
    <b>scale</b> 3
    <b>rotate</b> 20
    <b>masked</b> n
    <b>end</b>
</pre><p>Of course, multiple EPS pictures may be drawn with multiple <i>eps</i> instructions.</p><h2>geogrid</h2>
<p>Overlays a geographic grid onto the output map. <br/>
</p>
<pre>USAGE:    <b>geogrid</b> spacing unit
    <b>color</b> color
    <b>numbers</b> # [color]
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>width</b> #
    <b>end</b>
</pre>
<p>The <b>spacing</b> and spacing unit of the geographic grid is given on the main instruction line. The <b>spacing</b> unit is given as one of <b>d</b> for degrees, <b>m</b> for minutes, and <b>s</b> for seconds. The subsection instructions allow the user to specify the <b>color</b> of the geographic grid lines, whether coordinate <b>numbers</b> should appear on the geographic grid lines, the <b>width</b> of the lines (accepts decimal points [floating points] as well as integers), and if they should appear every grid line (1), every other grid line (2), etc., and what color the numbers should be. The defaults are black grid lines, unnumbered.</p>
<p>NOTE: The <b>geogrid</b> draws grid numbers on the east and south borders of the map.</p>
<p>This example would overlay a blue geographic grid with a spacing of 30 minutes onto the output map. Alternate grid lines would be numbered with yellow numbers. <br/>
</p>
<pre>EXAMPLE:
    <b>geogrid</b> 30 m
    <b>color</b> blue
    <b>numbers</b> 2 yellow
    <b>end</b>
</pre> <h2>greyrast</h2>
<p>Selects a raster map layer for output in shades of grey. <br/>
</p>
<pre>USAGE:    <b>greyrast</b> mapname
</pre>
<p>For each <i>ps.map</i> run, only one raster map layer can be requested (using either the <i>greyrast</i> or the <i>raster</i> instruction).</p> <h2>grid</h2>
<p>Overlays a coordinate grid onto the output map. <br/>
</p>
<pre>USAGE:    <b>grid</b> spacing
    <b>color</b> color
    <b>numbers</b> # [color]
    <b>cross</b> cross size
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>width</b> #
    <b>end</b>
</pre>
<p>The <b>spacing</b> of the grid is given (in the geographic coordinate system units) on the main instruction line. The subsection instructions allow the user to specify the <b>color</b> of the grid lines, whether coordinate <b>numbers</b> should appear on the grid lines, and if they should appear every grid line (1), every other grid line (2), etc., and what color the numbers should be. The <b>cross</b> argument draws grid intersection crosses instead of grid lines, with cross size given in geographic coordinate system units. The defaults are black grid lines, unnumbered.</p>
<p>This example would overlay a green grid with a spacing of 10000 meters (for a metered database, like UTM) onto the output map. Alternate grid lines would be numbered with red numbers. <br/>
</p>
<pre>EXAMPLE:
    <b>grid</b> 10000
    <b>color</b> green
    <b>numbers</b> 2 red
    <b>end</b>
</pre> <h2>group</h2>
<p>Selects an RGB imagery group for output. <br/>
</p>
<pre>USAGE:    <b>group</b> <i>groupname</i>
</pre>
<p>This is similar to <i>raster</i>, except that it uses an imagery group instead of a raster map layer. The group must contain three raster map layers, comprising the red, green and blue bands of the image.</p> <h2>header</h2>
<p>Prints the map header above the map. <br/>
</p>
<pre>USAGE:    <b>header</b>
    <b>file</b> header file
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>color</b> text color
    <b>end</b>
</pre>
<p>If the <i>file</i> sub-instruction is absent the header will consist of the map’s title and the project’s description. The text will be centered on the page above the map. The default text color is black.</p>
<p>If the <i>file</i> sub-instruction is given the header will consist of the text in the text file specified, with some special formatting keys:</p> <ul> <li>%% - a literal %</li> <li>%n - ? newline ?</li> <li>%_ - horizontal bar</li> <li>%c - &quot;&lt;raster name&gt; in mapset &lt;mapset name&gt;&quot;</li> <li>%d - today’s date</li> <li>%l - project name</li> <li>%L - project’s text description</li> <li>%m - mapset name</li> <li>%u - user name</li> <li>%x - mask info</li> <li>%- - advance to this character column number (see example below)</li>
</ul><p>Example header file:
</p><pre>%_
LOCATION: %-27l  DATE: %d
MAPSET:   %-27m  USER: %u
RASTER MAP: %c
MASK:     %x
%_
Produced by: US Army CERL, Champaign Illinois
Software:    GRASS
%_
</pre>
<p>This example prints (in red) whatever is in the file <i>soils.hdr</i> above the map, using a 20/72 inch Courier font. <br/>
</p>
<pre>EXAMPLE:
    <b>header</b>
    <b>file</b> soils.hdr
    <b>font</b> Courier
    <b>fontsize</b> 20
    <b>color</b> red
    <b>end</b>
</pre> <h2>labels</h2>
<p>Selects a labels file for output (see manual entry for <i></i> <i>v.label</i> <i>).</i> <br/>
</p>
<pre>USAGE:    <b>labels</b>  labelfile
    <b>font</b> font name
    <b>end</b>
</pre>
<p>NOTE: ps.map can read new option ’ROTATE:’ from labels file, which specifies counter clockwise rotation in degrees.</p>
<p>This example would paint labels from the labels file called <i>town.names</i>. Presumably, these labels would indicate the names of towns on the map. <br/>
</p>
<pre>EXAMPLE:
    <b>labels</b> town.names
    <b>end</b>
</pre> <h2>line</h2>
<p>Draws lines on the output map. <br/>
</p>
<pre>USAGE:    <b>line</b> east north east north
    <b>line</b> x% y% x% y%
    <b>color</b> color
    <b>width</b> #
    <b>masked</b> [y|n]
    <b>end</b>
</pre>
<p>The beginning and ending points of the line are entered on the main instruction. These points can be defined either by map coordinates or by using percentages of the geographic region. The user may also specify line <b>color</b>, <b>width</b> in points (1/72&quot;; accepts decimal values as well as integers), and if the line is to be <b>masked</b> by the current mask. (See manual entry for <i>r.mask</i> <i></i> for more information on the mask.) The line <b>width</b> (if given) is measured in points; an <i>i</i> directly following the number indicates that the width is given in inches instead.</p>
<p>This example would draw a yellow line from the point x=10% y=80% to the point x=30% y=70%. This line would be 2 points wide (2/72&quot;) and would appear even if there is a mask. <br/>
</p>
<pre>EXAMPLE:
    <b>line</b> 10% 80% 30% 70%
    <b>color</b> yellow
    <b>width</b> 2
    <b>masked</b> n
    <b>end</b>
</pre><p>Of course, multiple lines may be drawn with multiple <i>line</i> instructions.</p><h2>mapinfo</h2>
<p>Prints the portion of the map legend containing the scale, grid and region information, on or below the map. <br/>
</p>
<pre>USAGE:    <b>mapinfo</b>
    <b>where</b> x y
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>color</b> text color
    <b>background</b> box color|none
    <b>border</b> color|none
    <b>end</b>
</pre>
<p>The default location is immediately below the map, starting at the left edge of the map. The default text color is black. The default background box color is white.</p>
<p><i>border</i> will draw a border around the legend using the specified color. (see NAMED COLORS)</p>
<p>This example prints (in brown) the scale, grid and region information immediately below the map and starting 1.5 inches from the left edge of the page, using a 12/72 inch Courier font. <br/>
</p>
<pre>EXAMPLE:
    <b>mapinfo</b>
    <b>where</b> 1.5 0
    <b>font</b> Courier
    <b>fontsize</b> 12
    <b>color</b> brown
    <b>end</b>
</pre> <h2>maploc</h2>
<p>Positions the map on the page. <br/>
</p>
<pre>USAGE:    <b>maploc</b>  x y [width height]
</pre>
<p>The upper left corner of the map will be positioned <i>x</i> inches from the left edge of the page and <i>y</i> inches from the top of the page. If <i>width</i> and <i>height</i> (in inches) are present, the map will be rescaled, if necessary, to fit.</p>
<p>This example positions the upper left corner of the map 2.0 inches from the left edge and 3.5 inches from the top edge of the map. <br/>
</p>
<pre>EXAMPLE:
    <b>maploc</b> 2.0 3.5
</pre> <h2>maskcolor</h2>
<p>Color to be used for mask. <br/>
</p>
<pre>USAGE:    <b>maskcolor</b>  color
</pre> <h2>outline</h2>
<p>Outlines the areas of a raster map layer with a specified color. <br/>
</p>
<pre>USAGE:    <b>outline</b>
    <b>color</b>  color
    <b>width</b>  width of line in points
    <b>end</b>
</pre>
<p>Distinct areas of the raster map will be separated from each other visually by drawing a border (or outline) in the specified <b>color</b> (default: black). For <b>width</b> the program accepts decimal points [floating points] as well as integers. Note: it is important the user enter the instruction <b>end</b> even if a color is not chosen. (It is hoped that in the future the outline of a different raster map layer other than the one currently being painted may be placed on the map.)</p>
<p>This example would outline the category areas of the <i>soils</i> raster map layer in grey. <br/>
</p>
<pre>EXAMPLE:
    <b>raster</b> soils
    <b>outline</b>
    <b>color</b> grey
    <b>width</b> 2
    <b>end</b>
</pre> <h2>paper</h2>
<p>Specifies paper size and margins. <br/>
</p>
<pre>USAGE:    <b>paper</b> paper name
    <b>height</b> #
    <b>width</b> #
    <b>left</b> #
    <b>right</b> #
    <b>bottom</b> #
    <b>top</b> #
    <b>end</b>
</pre>
<p><b>paper</b> may select predefined paper name (a4,a3,a2,a1,a0,us-legal,us-letter,us-tabloid). Default paper size is a4. The measures are defined in <i>inches</i>. <b>left</b>, <b>right</b>, <b>bottom</b> and <b>top</b> are paper margins. If the plot is rotated with the <b>-r</b> command line flag, measures are applied to the <i>rotated</i> page.</p>

<pre>EXAMPLE:
    <b>paper</b> a3
    <b>end</b>
</pre>

<pre>EXAMPLE:
    <b>paper</b>
    <b>width</b> 10
    <b>height</b> 10
    <b>left</b> 2
    <b>right</b> 2
    <b>bottom</b> 2
    <b>top</b> 2
    <b>end</b>
</pre> <h2>point</h2>
<p>Places additional points or icons on the output map. <br/>
</p>
<pre>USAGE:    <b>point</b> east north
    <b>point</b> x% y%
    <b>color</b> color
    <b>fcolor</b> color
    <b>symbol</b> symbol group/name
    <b>size</b> #
    <b>width</b> #
    <b>rotate</b> #
    <b>masked</b> [y|n]
    <b>end</b>
</pre>
<p>The point location is entered in the main instruction line by giving either the map coordinates or by using percentages of the geographic region. The user may also specify the point <b>color</b>, the <b>size</b> of symbol in points, the rotation angle (in degrees CCW), and whether the point is to be <b>masked</b> by the current mask. (See manual entry for <i> r.mask</i> <i></i> for more information on the mask.) The symbol line <b>width</b> (if given) is measured in points; an <i>i</i> directly following the number indicates that the width is given in inches instead. If a <b>width</b> is not given it will be set proportional to the symbol size.</p>
<p>This example would place a purple diamond (from icon file <i>diamond</i>) at the point (E456000 N7890000). This diamond would be the the size of a 15 points and would not be masked by the current mask. <br/>
</p>
<pre>EXAMPLE:
    <b>point</b> 456000 7890000
    <b>fcolor</b> purple
    <b>color</b> black
    <b>symbol</b> basic/diamond
    <b>size</b> 15
    <b>masked</b> n
    <b>end</b>
</pre><p>Of course, multiple points may be drawn with multiple <i>point</i> instructions.</p><h2>psfile</h2>
<p>Copies a file containing PostScript commands into the output file.</p>
<p><b>Note:</b> <i>ps.map</i> will not search for this file. The user must be in the correct directory or specify the full path on the <b>psfile</b> instruction. (Note to /bin/csh users: ~ won’t work with this instruction). <br/>
</p>
<pre>USAGE:    <b>psfile</b> filename
</pre><p>This example copies the file &quot;logo.ps&quot; into the output file.
</p><pre>EXAMPLE:
    <b>psfile</b> logo.ps
</pre> <h2>raster</h2>
<p>Selects a raster map layer for output. <br/>
</p>
<pre>USAGE:    <b>raster</b> mapname
</pre>
<p>For each <i>ps.map</i> run, only one raster map layer (or set of layers or imagery group; see below) can be requested. If no raster map layer is requested, a completely white map will be produced. It can be useful to select no raster map layer in order to provide a white background for vector maps.</p>
<p>Note that an imagery group selected with the <i>group</i> option, or a set of three raster layers selected with the <i>rgb</i> option, count as a raster map layer for the purposes of the preceding paragraph.</p>
<p>The PostScript file’s internal title will be set to the raster map’s title, which in turn may be set with the <i>r.support</i> module.</p>
<p>This example would paint a map of the raster map layer <i>soils</i>. <br/>
</p>
<pre>EXAMPLE:
    <b>raster</b> soils
</pre> <h2>read</h2>
<p>Provides <i>ps.map</i> with a previously prepared input stream. <br/>
</p>
<pre>USAGE:    <b>read</b> previously prepared UNIX file
</pre>
<p>Mapping instructions can be placed into a file and read into <i>ps.map.</i></p>
<p><b>Note:</b> <i>ps.map</i> will not search for this file. The user must be in the correct directory or specify the full path on the <b>read</b> instruction. (Note to /bin/csh users: ~ won’t work with this instruction).</p>
<p>This example reads the UNIX file <i>pmap.roads</i> into <i>ps.map</i>. This file may contain all the <i>ps.map</i> instructions for placing the vector map layer <i>roads</i> onto the output map. <br/>
</p>
<pre>EXAMPLE:
    <b>read</b> pmap.roads
</pre><p>The user may have created this file because this vector map layer is particularly useful for many <i>ps.map</i> outputs. By using the <b>read</b> option, the user need not enter all the input for the <b>vector</b> instruction, but simply <b>read</b> the previously prepared file with the correct instructions.</p><h2>rectangle</h2>
<p>Draws rectangle on the output map. <br/>
</p>
<pre>USAGE:    <b>rectangle</b> east north east north
    <b>rectangle</b> x% y% x% y%
    <b>color</b> color
    <b>fcolor</b> fill color
    <b>width</b> #
    <b>masked</b> [y|n]
    <b>end</b>
</pre>
<p>The two corners of the rectangle are entered on the main instruction. These points can be defined either by map coordinates or by using percentages of the geographic region. The user may also specify line <b>color</b>, fill color <b>fcolor</b>, <b>width</b> in points (accepts decimal points [floating points] as well as integers), and if the rectangle is to be <b>masked</b> by the current mask. (See manual entry for <i>r.mask</i> for more information on the mask.) The border line <b>width</b> (if given) is measured in points; an <i>i</i> directly following the number indicates that the width is given in inches instead. <br/> Multiple rectangles may be drawn by using multiple <i>rectangle</i> instructions.</p>
<p>This example would draw a yellow rectangle filled by green from the point x=10% y=80% to the point x=30% y=70%. The border line would be 1/16&quot; wide and would appear even if there is a mask. <br/>
</p>
<pre>EXAMPLE:
    <b>rectangle</b> 10% 80% 30% 70%
    <b>color</b> yellow
    <b>fcolor</b> green
    <b>width</b> 0.0625i
    <b>masked</b> n
    <b>end</b>
</pre> <h2>region</h2>
<p>Places the outline of a smaller geographic region on the output. <br/>
</p>
<pre>USAGE:    <b>region</b> regionfile
    <b>color</b> color
    <b>width</b> #
    <b>end</b>
</pre>
<p>Geographic region settings are created and saved using <i> the</i> <i>g.region</i> module. The <i>ps.map</i> <i>region</i> option can be used to show an outline of a smaller region which was printed on a separate run of <i>ps.map</i> on other user-created maps.</p>
<p>The user can specify the <b>color</b> and the <b>width</b> in point units (accepts decimal points [floating points] as well as integers) of the outline. The default is a black border of one point width (1/72&quot;).</p>
<p>This example would place a white outline, 2 points wide, of the geographic region called <i>fire.zones</i> onto the output map. This geographic region would have been created and saved using <i>g.region</i>. <br/>
</p>
<pre>EXAMPLE:
    <b>region</b> fire.zones
    <b>color</b> white
    <b>width</b> 2
    <b>end</b>
</pre> <h2>rgb</h2>
<p>Selects three raster map layers for output as an RGB color image. <br/>
</p>
<pre>USAGE:    <b>rgb</b> <i>red</i> <i>green</i> <i>blue</i>
</pre>
<p>This is similar to <i>raster</i>, except that it uses three raster map layers instead of a single layer. The three layers are composed to form a color image, similar to <i>d.rgb</i>.</p>
<p>For each layer, only one of the components of the layer’s color table is used: the red component for the red layer, and so on. This will give the desired result if all of the layers have a grey-scale color table, or if each layer’s color table uses the hue appropriate to the layer.</p> <h2>scale</h2>
<p>Selects a scale for the output map. <br/>
</p>
<pre>USAGE:    <b>scale</b> <i>scale</i>
</pre>
<p>The scale can be selected either as:</p>
<dl> 
 
<dd>a relative ratio, e.g. 1:25000;</dd> 
 
<dd>an absolute width of the printed map, e.g. 10 inches;</dd> 
 
<dd>the number of printed paper panels, e.g. 3 panels <i>.I</i> (at the present time, only 1 panel is supported);</dd> 
 
<dd>the number of miles per inch, e.g. 1 inch equals 4 miles.</dd>
</dl>
<p>This example would set the scale of the map to 1 unit = 25000 units. <br/>
</p>
<pre>EXAMPLE:
    <b>scale</b> 1:25000
</pre> <h2>scalebar</h2>
<p>Draws a scalebar on the map. <br/>
</p>
<pre>USAGE:    <b>scalebar</b> [f|s]
    <b>where</b> x y
    <b>length</b> overall distance in map units
    <b>units</b> [auto|meters|kilometers|feet|miles|nautmiles]
    <b>height</b> scale height in inches
    <b>segment</b> number of segments
    <b>numbers</b> #
    <b>fontsize</b> font size
    <b>background</b> [Y|n]
    <b>end</b>
</pre>
<p>Draw one of two types of scale bar. Fancy (f) draws alternating black and white scale boxes. Simple (s) draws a plain line scale. The default type is fancy. The subsection instructions allow the user to set <b>where</b> the scalebar is placed, the <b>length</b> of the scalebar (in geographic coordinate system units, or those given by <b>units</b>), the <b>height</b> of the scalebar in inches, and the number of <b>segments</b> (or tics for simple). The <b>number</b> of annotations numbers every n-th segment. The <b>background</b> command can turn off the background box for the text.</p>
<p>The scalebar <b>length</b> is the only required argument. The defaults are a fancy scalebar with 4 segments, each segment labeled, and a height of 0.1 inches. The default location is 2 inches from the top of the page and halfway across.</p>
<p>NOTE: The scalebar is centered on the location given.</p>
<p>This example draws a simple scalebar 1000 meters (for a metered database, like UTM) long, with tics every 200 meters, labeled every second tic. The scalebar is drawn 5 inches from the top and 4 inches from the left and is 0.25 inches high. <br/>
</p>
<pre>EXAMPLE:
    <b>scalebar</b> s
    <b>where</b> 4 5
    <b>length</b> 1000
    <b>height</b> 0.25
    <b>segment</b> 5
    <b>numbers</b> 2
    <b>end</b>
</pre> <h2>setcolor</h2>
<p>Overrides the color assigned to one or more categories of the raster map layer. <br/>
</p>
<pre>USAGE:    <b>setcolor</b> cat(s) color
</pre>
<p>This example would set the color for categories 2,5 and 8 of the raster map layer <i>watersheds</i> to white and category 10 to green. (<b>NOTE</b>: no spaces are inserted between the category values.) <br/>
</p>
<pre>EXAMPLE:
    <b>raster</b> watersheds
    <b>setcolor</b> 2,5,8 white
    <b>setcolor</b> 10 green
</pre>
<p>Of course, <i>setcolor</i> can be requested more than once to override the default color for additional categories. More than one category can be changed for each request by listing all the category values separated by commas (but with no spaces). Also ranges can be included, for example &quot;1,2,6-10,12&quot;. Colors for &quot;null&quot; and the &quot;default&quot; (i.e. out-of-range) color may also be reassigned.</p> <h2>text</h2>
<p>Places text on the map. <br/>
</p>
<pre>USAGE:    <b>text</b>  east north text
    <b>text</b>  x% y% text
    <b>font</b> fontname
    <b>color</b> color|none
    <b>width</b> #
    <b>hcolor</b> color|none
    <b>hwidth</b> #
    <b>background</b> color|none
    <b>border</b> color|none
    <b>fontsize</b> font size
    <b>size</b> #
    <b>ref</b> reference point
    <b>rotate</b> degrees CCW
    <b>xoffset</b> #
    <b>yoffset</b> #
    <b>opaque</b> [y|n]
    <b>end</b>
</pre>
<p>The user specifies where the text will be placed by providing map coordinates or percentages of the geographic region. The text follows these coordinates on the same instruction line. More than one line of text can be specified by notating the end of a line with <b>\n</b> (e.g. USA<b>\n</b>CERL).</p>
<p>The user can then specify various text features:</p>
<p><b>font:</b> the PostScript font. Common possibilities are listed at the start of this help page. The default is Helvetica.</p>
<p><b>color</b> (see NAMED COLORS);</p>
<p><b>width</b> of the lines used to draw the text to make thicker letters (accepts decimal points [floating points] as well as integers);</p>
<p><b>size</b> and <b>fontsize.</b>  <b>size</b> gives the vertical height of the letters in meters on the ground (text size will grow or shrink depending on the scale at which the map is painted). Alternatively <b>fontsize</b> can set the font size directly. If neither <b>size</b> or <b>fontsize</b> is given, a default font size of 10 will be used;</p>
<p>the highlight color (<b>hcolor</b>) and the width of the highlight color (<b>hwidth</b>);</p>
<p>the text-enclosing-box <b>background</b> color; the text box <b>border</b> color;</p>
<p><b>ref.</b> This reference point specifies the text handle - what part of the text should be placed on the location specified by the map coordinates. Reference points can refer to: [lower|upper|center] [left|right|center] of the text to be printed; The default is center center, i.e. the text is centered on the reference point.</p>
<p><b>rotate</b> sets the text rotation angle, measured in degrees counter-clockwise.</p>
<p><b>yoffset</b>, which provides finer placement of text by shifting the text a vertical distance in points (1/72&quot;) from the specified north. The vertical offset will shift the location to the south if positive, north if negative;</p>
<p><b>xoffset</b>, which shifts the text a horizontal distance in points from the specified east The horizontal offset will shift the location east if positive, west if negative;</p>
<p><b>opaque</b>, whether or not the text should be <b>opaque</b> to vectors. Entering <b>no</b> to the opaque option will allow the user to see any vectors which go through the text’s background box. Otherwise, they will end at the box’s edge.</p>
<p>The following example would place the text <i>SPEARFISH LAND COVER</i> at the coordinates E650000 N7365000. The text would be a total of 3 points wide (2 pixels of red text and 1 pixel black highlight), have a white background enclosed in a red box, and be 500 meters in size. The lower right corner of the text would be centered over the coordinates provided. All vectors on the map would stop at the border of this text. <br/>
</p>
<pre>EXAMPLE:
    <b>text</b> 650000 7365000 SPEARFISH LAND COVER
    <b>font</b> romand
    <b>color</b> red
    <b>width</b> 2
    <b>hcolor</b> black
    <b>hwidth</b> 1
    <b>background</b> white
    <b>border</b> red
    <b>size</b> 500
    <b>ref</b> lower left
    <b>opaque</b> y
    <b>end</b>
</pre> <h2>vareas</h2>
<p>Selects a vector map layer for output and plots areas. <br/>
</p>
<pre>USAGE:    <b>vareas</b> vectormap
    <b>layer</b> # (layer number used with cats/where option)
    <b>cats</b> list of categories (e.g. 1,3,5-7)
    <b>where</b> SQL where statement
    <b>masked</b> [y|n]
    <b>color</b> color
    <b>fcolor</b> color
    <b>rgbcolumn</b> column
    <b>width</b> #
    <b>label</b> label to use in legend
    <b>lpos</b> position in legend
    <b>pat</b> pattern file
    <b>pwidth</b> #
    <b>scale</b> #
    <b>end</b>
</pre>
<p>The user can specify:</p>
<p><b>color</b> - color of the vector lines or area boundaries;</p>
<p><b>fcolor</b> - the area fill color;</p>
<p><b>rgbcolumn</b> - name of color definition column used for the area fill color;</p>
<p><b>width</b> - width of the vectors lines or area boundaries in points (accepts decimal points [floating points] as well as integers);</p>
<p><b>masked</b> - whether or not the raster map layer is to be masked by the current mask; (see manual entry <i>r.mask</i> for more information on the mask)</p>
<p><b>cats</b> - which categories should be plotted (default is all);</p>
<p><b>where</b> - select features using a SQL where statement. For example: vlastnik = ’Cimrman’;</p>
<p><b>label</b> - for description in vlegend. Default is: map(mapset);</p>
<p><b>lpos</b> - position vector is plotted in legend. If lpos is 0 then this vector is omitted in legend. If more vectors used the same lpos then their symbols in legend are merged and label for first vector is used.</p>
<p><b>pat</b> - full path to pattern file. The pattern file contains header and simple PostScript commands. It is similar to EPS but more limited, meaning that while each pattern file is a true EPS file, most EPS files are not useful as pattern files because they contain restricted commands. Color of patterns are set by <b>fcolor</b> (red, green, ..., none, R:G:B). Color of the boundaries remain set by the <b>color</b> instruction. Pattern may be scaled with the <b>scale</b> command. Several standard hatching patterns are provided in $GISBASE/etc/paint/patterns/. Demonstrative images can be found on the GRASS Wiki site. You can also create your own custom pattern files in a text editor. Example of pattern file: <br/>
</p>
<pre>%!PS-Adobe-2.0 EPSF-1.2
%%BoundingBox: 0 0 10 10
newpath
5 0 moveto
5 10 lineto
stroke
</pre>
<p><b>scale</b> - pattern scale</p>
<p><b>pwidth</b> - pattern line width, width is used by pattern until the width is overwritten in pattern file.</p>

<pre>EXAMPLE:
    <b>vareas</b> forest
    <b>color</b> blue
    <b>width</b> 1
    <b>masked</b> y
    <b>cats</b> 2,5-7
    <b>end</b>
</pre> <h2>vlines</h2>
<p>Selects a vector map layer for output and plots lines. <br/>
</p>
<pre>USAGE:    <b>vlines</b> vectormap
    <b>type</b> line and/or boundary
    <b>layer</b> # (layer number used with cats/where option)
    <b>cats</b> list of categories (e.g. 1,3,5-7)
    <b>where</b> SQL where statement like: vlastnik = ’Cimrman’
    <b>masked</b> [y|n]
    <b>color</b> color
    <b>rgbcolumn</b> column
    <b>width</b> #
    <b>cwidth</b> #
    <b>hcolor</b> color
    <b>hwidth</b> #
    <b>offset</b> #
    <b>coffset</b> #
    <b>ref</b> left|right
    <b>style</b> 00001111
    <b>linecap</b> style
    <b>label</b> label
    <b>lpos</b> #
    <b>end</b>
</pre>
<p>The user can specify:</p>
<p><b>type</b> - the default is lines only;</p>
<p><b>color</b> - color of the vector lines or area boundaries;</p>
<p><b>rgbcolumn</b> - name of color definition column used for the vector lines or area boundaries;</p>
<p><b>width</b> - width of the vectors lines or area boundaries in points (accepts decimal points [floating points] as well as integers);</p>
<p><b>cwidth</b> - width of the vectors lines. If cwidth is used then width of line is equal to cwidth * category value and width is used in legend;</p>
<p><b>hcolor</b> - the highlight color for the vector lines;</p>
<p><b>hwidth</b> - the width of the highlight color in points;</p>
<p><b>offset</b> (experimental) - offset for the vectors lines in points (1/72&quot;) for plotting parallel lines in distance equal to offset (accepts positive or negative decimal points). Useful to print streets with several parallel lanes;</p>
<p><b>coffset</b> (experimental) - offset for the vectors lines. If coffset is used then offset of line is equal to coffset * category value and offset is used in legend;</p>
<p><b>ref</b> (experimental) - line justification.</p>
<p><b>masked</b> - whether or not the raster map layer is to be masked by the current mask; (see manual entry <i>r.mask</i> for more information on the mask);</p>
<p><b>style</b> - the line style allows the vectors to be dashed in different patterns. This is done by either typing &quot;solid&quot;, &quot;dashed&quot;, &quot;dotted&quot;, or &quot;dashdotted&quot;, or as a series of 0’s and 1’s in a desired sequence or pattern. The first block of repeated zeros or ones represents &quot;draw&quot;, the second block represents &quot;blank&quot;. An even number of blocks will repeat the pattern, an odd number of blocks will alternate the pattern. The default is &quot;solid&quot;;</p>
<p><b>linecap</b> - the linecap specifies the look of the ends of the line, or the end of the dashes in a dashed line. The parameters are: ’butt’ for butt caps (default), ’round’ for round caps and ’extended_butt’ for extended butt caps. The shape of the round and the extended butt caps is related to the line thickness: for round butts the radius is half the linewidth, while for extended butt the line will extend for half the linewidth.</p>
<p><b>cats</b> - which categories should be plotted (default is all);</p>
<p><b>label</b> - for description in vlegend. Default is: map(mapset);</p>
<p><b>lpos</b> - position vector is plotted in legend. If lpos is 0 then this vector is omitted in legend. If more vectors used the same lpos then their symbols in legend are merged and label for first vector is used.</p>

<pre>EXAMPLE:
    <b>vlines</b> streams
    <b>color</b> blue
    <b>width</b> 2
    <b>hcolor</b> white
    <b>hwidth</b> 1
    <b>masked</b> y
    <b>cats</b> 2
    <b>label</b> Streams - category 2
    <b>end</b>
</pre> <h2>vpoints</h2>
<p>Selects vector point data to be placed on the output map <br/>
</p>
<pre>USAGE:    <b>vpoints</b> vectormap
    <b>type</b> point and/or centroid
    <b>layer</b> # (layer number used with cats/where/sizecol options)
    <b>cats</b> list of categories (e.g. 1,3,5-7)
    <b>where</b> SQL where statement like: vlastnik = ’Cimrman’
    <b>masked</b> [y|n]
    <b>color</b> color
    <b>fcolor</b> color
    <b>rgbcolumn</b> column
    <b>width</b> #
    <b>eps</b> epsfile
    <b>symbol</b> symbol group/name
    <b>size</b> #
    <b>sizecolumn</b> attribute column used for symbol sizing
    <b>scale</b> scaling factor for sizecolumn values
    <b>rotate</b> #
    <b>rotatecolumn</b> column
    <b>label</b> legend label
    <b>lpos</b> position in legend
    <b>end</b>
</pre>
<p>The user may specify the the <b>color</b> of the sites (see section on NAMED COLORS); either the GRASS <b>symbol</b> or the <b>eps</b> Encapsulated Postscript file to be used to represent the presence of a site (if ’<b>$</b>’ is used in the EPS file path it will be replaced by category number); and <b>rotate</b> (in degrees) for counter-clockwise rotation. <br/> The size of the icon (number of times larger than the size it is in the icon file) is typically given by the <b>size</b> option. Alternatively the size of the symbol or EPS graphic can be taken from an attribute column by using the <b>sizecolumn</b> command. The value given by <b>sizecolumn</b> may be scaled by using the <b>scale</b> factor setting (default scaling is 1.0). In a similar manner symbol color can be read from <b>rgbcolumn</b> and the rotation angle read from <b>rotatecolumn</b>. <br/>
</p>
<pre>EXAMPLE:
    <b>vpoints</b> windmills
    <b>color</b> blue
    <b>symbol</b> mills/windmill
    <b>size</b> 10
    <b>end</b>
</pre> <h2>vlegend</h2>
<p>Prints the portion of the map legend containing the vector information, on or below the map. <br/>
</p>
<pre>USAGE:    <b>vlegend</b>
    <b>where</b> x y
    <b>font</b> font name
    <b>fontsize</b> font size
    <b>width</b> width of color symbol
    <b>cols</b> number of columns to print
    <b>span</b> column separation
    <b>border</b> color|none
    <b>end</b>
</pre>
<p>The default location is immediately below the legend containing the scale, grid and region information, starting at the left edge of the map. If the <i>where</i> instruction is present and <i>y</i> is less than or equal to zero, the vector legend will be positioned immediately below the map, starting <i>x</i> inches from the left edge of the page.</p>
<p><i>width</i> is the width in inches of the color symbol (for lines) in front of the legend text. The default is 1/24 * fontsize inches.</p>
<p><i>cols</i> is the number of columns to split the legend into. The default is one column. The maximum number of columns is 10, or equal to the number of legend entries if there are less than 10 entries.</p>
<p><i>span</i> is the column separation distance between the left edges of two columns in a multicolumn legend. It is given in inches. The default is automatic scaling based on the left margin and the right hand side of the map box.</p>
<p><i>border</i> will draw a border around the legend using the specified color. (see NAMED COLORS)</p>
<p>Alternatively, the user can create a custom legend by using the rectangle, point, and text instructions.</p>
<p>See also the colortable command for creating raster map legends.</p>
<p>This example prints the vector legend immediately below the map and starting 4.5 inches from the left edge of the page, using a 12/72 inch Helvetica font. <br/>
</p>
<pre>EXAMPLE:
    <b>vlegend</b>
    <b>where</b> 4.5 0
    <b>font</b> Courier
    <b>fontsize</b> 12
    <b>end</b>
</pre> <h2>end</h2>
<p>Terminates input and begin painting the map. <br/>
</p>
<pre>USAGE:    <b>end</b>
</pre> <h2>EXAMPLES</h2>
<p>The following are examples of <i>ps.map</i> script files.</p> <h3>Simple example</h3>
<p>The file has been named <i>simple_map.txt</i>: <br/>
</p>
<pre><i># this ps.map example draws a map of Wake county, NC</i>
<b>raster</b> elevation
<b>vlines</b> roadsmajor
  <b>color</b> 30:144:255
  <b>width</b> 2
  <b>end</b>
<b>text</b> 50% 105% Wake County Terrain and Roads
   <b>size</b> 550
   <b>end</b>
<b>end</b>
</pre>
<p>Generate map as Postsript file: <br/>
</p>
<pre>ps.map input=simple_map.txt output=simple_map.ps
</pre>
<p><i>Figure: Result of for the a simple Wake county terrain and roads example</i></p> <h3>More complicated example</h3>
<p>The following is content of a file named <i>elevation_map.txt</i>: <br/>
</p>
<pre><i># this ps.map example draws a map of Wake county, NC</i>
<b>raster</b> elevation
<b>colortable</b> y
  <b>where</b> 1 6.0
  <b>cols</b> 4
  <b>width</b> 4
  <b>font</b> Helvetica
  <b>end</b>
<b>setcolor</b> 6,8,9 white
<b>setcolor</b> 10 green
<b>vlines</b> streams
  <b>width</b> 0.1
  <b>color</b> blue
  <b>masked</b> n
  <b>label</b> streams
  <b>end</b>
<b>vlines</b> roadsmajor
  <b>width</b> 1.5
  <b>style</b> 1111
  <b>color</b> grey
  <b>masked</b> n
  <b>label</b> major roads
  <b>end</b>
<b>vlegend</b>
  <b>where</b> 4.5 0
  <b>font</b> Courier
  <b>fontsize</b> 8
  <b>end</b>
<b>text</b> 30% 100% Wake County Terrain
  <b>color</b> black
  <b>width</b> 1
  <b>background</b> white
  <b>size</b> 550
  <b>ref</b> lower left
  <b>end</b>
<b>text</b> 92% -25% meters
  <b>color</b> black
  <b>width</b> 1
  <b>background</b> white
  <b>size</b> 550
  <b>ref</b> lower left
  <b>end</b>
<b>scale</b> 1:125000
<b>scalebar</b> f
  <b>where</b> 1.5 5.5
  <b>length</b> 5000
  <b>height</b> 0.05
  <b>segment</b> 5
  <b>numbers</b> 5
  <b>end</b>
<b>geogrid</b> 60 s
  <b>color</b> gray
  <b>numbers</b> 2 black
  <b>end</b>
<b>paper</b> a4
   <b>end</b>
<b>end</b>
</pre>
<p>This script file can be entered at the command line: <br/>
</p>
<pre># First set the region
g.region raster=elevation
# Generate map as Postsript file
ps.map input=elevation_map.txt output=elevation.ps
</pre>
<p><i>Figure: Result of for the more complicated Wake county, NC example</i></p>
<p>More examples can be found on the GRASS Wiki help site.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.gui.psmap,</i> <i>g.region,</i> <i>v.label,</i> <i>wxGUI</i> <i></i></p> <h2>AUTHORS</h2>
<p>Paul Carlson, USDA, SCS, NHQ-CGIS <br/> Modifications: Radim Blazek, Glynn Clements, Bob Covill, Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: ps.map source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | PostScript index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
