---
title: "g.gui.psmap(1)"
name: "g-gui-psmap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-psmap/"
description: "g.gui.psmap – Tool for creating hardcopy map outputs."
---

<p><i></i><b>g.gui.psmap</b> - Tool for creating hardcopy map outputs.</p> <h2>KEYWORDS</h2>
<p>general, GUI, printing</p> <h2>SYNOPSIS</h2>
<p>g.gui.psmap g.gui.psmap --help g.gui.psmap [file=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>File containing mapping instructions to load <br/> See ps.map manual for details</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>wxGUI Cartographic Composer</b> also called <i>wx.psmap</i> is a <i>wxGUI</i> extension which allows the user to create interactively hardcopy map outputs. This tool generates <i>ps.map</i> configuration file and then runs <i>ps.map</i> to create PostScript output. There are two modes - <i>Draft mode</i> for map composing and <i>Preview mode</i> (requires Python Imaging Library) to see how the result will look like. In draft mode map features (like legend or scalebar) are represented by a colored rectangle with a label.</p>
<p>Possible output files:</p> <ul> <li><i>ps.map</i> instructions file</li> <li>PostScript/EPS file</li> <li>PDF (using ps2pdf)</li>
</ul><p>Cartographic Composer enables to load in saved instructions file. Loading instruction files created by Cartographic Composer is more robust, as opposed to loading files created manually.</p>
<p>Currently supported <i>ps.map</i> instructions:</p> <ul> <li>paper</li> <li>maploc</li> <li>scale</li> <li>border</li> <li>raster</li> <li>colortable</li> <li>vpoints</li> <li>vlines</li> <li>vareas</li> <li>vlegend</li> <li>text</li> <li>scalebar</li> <li>mapinfo</li> <li>point</li> <li>line</li> <li>rectangle</li> <li>labels</li>
</ul> <h3>CARTOGRAPHIC COMPOSER TOOLBAR</h3>
<dl> 
<dt>  <i>Generate instructions file</i></dt> 
<dd>Generates and saves text file with mapping instructions.</dd> 
<dt>  <i>Load instructions file</i></dt> 
<dd>Load text file with mapping instructions.</dd> 
<dt>  <i>Page setup</i></dt> 
<dd>Specify paper size, margins and orientation.</dd> 
<dt>  <i>Pointer</i></dt> 
<dd>Select object on the paper by clicking, drag the cursor while pressing the left mouse button to move it or resize object (currently only map frame) by clicking on a small black box in its bottom right corner. Double click to show object properties dialog</dd> 
<dt>  <i>Pan</i></dt> 
<dd>Drag the pan cursor while pressing the left mouse button to move your view.</dd> 
<dt>  <i>Zoom in</i></dt> 
<dd>Interactive zooming with the mouse in both draft and preview mode. Drawing a box or just a left click with the mouse and zoom-in cursor causes the display to zoom in so that the area defined by the box fills the display.</dd> 
<dt>  <i>Zoom out</i></dt> 
<dd>Interactive zooming with the mouse in both draft and preview mode. Drawing a box or just a left click with the mouse and zoom-out cursor causes the display to zoom out so that the area displayed shrinks to fill the area defined by the box.</dd> 
<dt>  <i>Zoom to page</i></dt> 
<dd>Zoom to display the entire page</dd> 
<dt>  <i>Map frame</i></dt> 
<dd>Click and drag to place map frame. If map frame is already drawn, open a dialog to set its properties.</dd> 
<dt>  <i>Raster map</i></dt> 
<dd>Shows a dialog to add or change the raster map.</dd> 
<dt>  <i>Vector map</i></dt> 
<dd>Shows a dialog to add or change current vector maps and their properties:</dd> 
<dt><i>Data selection</i></dt> 
<dd>Select data to draw:</dd> 
<dt><i>Feature type</i></dt> 
<dd>Select which data type to draw. In case of point data, points or centroids can be drawn, in case of line data, lines or boundaries.</dd> 
<dt><i>Layer selection</i></dt> 
<dd>Select layer and limit data by a SQL query or chose only certain categories.</dd> 
<dt><i>Mask</i></dt> 
<dd>Whether to use mask or not.</dd> 
<dt><i>Colors</i></dt> 
<dd>Color settings:</dd> 
<dt><i>Outline</i></dt> 
<dd>Select outline color and width in points. In case of lines, outline means highlighting.</dd> 
<dt><i>Fill</i></dt> 
<dd>Select fill color, one color for all vector elements or color from rgb column.</dd> 
<dt><i>Size and style</i></dt> 
<dd>Sets size, style, symbols, pattern; depends on data type:</dd> 
<dt><i>Symbology</i></dt> 
<dd>Available for point data. Choose symbol or EPS file to draw points with.</dd> 
<dt><i>Line style</i></dt> 
<dd>Available for line data. Select line style (solid, dashed, ...) and the look of the ends of the line (butt, round, ...)</dd> 
<dt><i>Pattern</i></dt> 
<dd>Available for areas. Choose pattern file and set the width of the pattern.</dd> 
<dt><i>Size</i></dt> 
<dd>Available for point data. Choose size (number of times larger than the size in the icon file) as a single value or take the size from a map table column.</dd> 
<dt><i>Rotation</i></dt> 
<dd>Available for point data. Rotate symbols counterclockwise with the given value or with the value from a map table column</dd> 
<dt><i>Width</i></dt> 
<dd>Available for line data. Set line width in points or take the value from a map table column.</dd> 
<dt>  <i>Add overlays</i></dt> 
<dd>Add overlays: vector labels, grid (not yet implemented)</dd> 
<dt>  <i>Add labels</i></dt> 
<dd>Add vector labels created beforehand by v.label module.</dd> 
<dt>  <i>Add map elements</i></dt> 
<dd>Add map elements: legend, scalebar, map info, text</dd> 
<dt>  <i>Add legend</i></dt> 
<dd>Add raster or vector legend or edit their properties.</dd> 
<dt>  <i>Add map info</i></dt> 
<dd>Add information about region, grid and scale or edit map info properties.</dd> 
<dt>  <i>Add scalebar</i></dt> 
<dd>Add scalebar or edit its properties.</dd> 
<dt>  <i>Add text</i></dt> 
<dd>Add text label.</dd> 
<dt>  <i>Remove selected element</i></dt> 
<dd>Select an object and remove it. Pressing Delete key does the same.</dd> 
<dt>  <i>Show preview</i></dt> 
<dd>Generates output and switches to Preview mode to see the result. Be patient, it can take a while.</dd> 
<dt>  <i>Generate hardcopy map output in PS</i></dt> 
<dd>Generates hardcopy map output in PostScript/EPS file.</dd> 
<dt>  <i>Generate hardcopy map output in PDF</i></dt> 
<dd>Generates hardcopy map output in PDF using ps2pdf or Ghostscript gswin32c/gswin64c (OS MS Windows platform only).</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p>See also wiki page.</p> <h2>AUTHOR</h2>
<p>Anna Kratochvilova, Czech Technical University in Prague, Czech Republic (bachelor’s final project 2011, mentor: Martin Landa)</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Cartographic Composer source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
