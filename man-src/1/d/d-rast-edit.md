---
title: "d.rast.edit(1)"
name: "d-rast-edit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rast-edit/"
description: "d.rast.edit – Edits cell values in a raster map."
---

<p><i></i><b>d.rast.edit</b> - Edits cell values in a raster map.</p> <h2>KEYWORDS</h2>
<p>display, editing, raster</p> <h2>SYNOPSIS</h2>
<p>d.rast.edit d.rast.edit --help d.rast.edit input=name output=name [aspect=name] [width=integer] [height=integer] [size=integer] [rows=integer] [cols=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>aspect</b>=<i>name</i></dt> 
<dd>Name of input aspect raster map</dd> 
<dt><b>width</b>=<i>integer</i></dt> 
<dd>Width of display canvas <br/> Default: <i>640</i></dd> 
<dt><b>height</b>=<i>integer</i></dt> 
<dd>Height of display canvas <br/> Default: <i>480</i></dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Minimum size of each cell <br/> Default: <i>12</i></dd> 
<dt><b>rows</b>=<i>integer</i></dt> 
<dd>Maximum number of rows to load <br/> Default: <i>100</i></dd> 
<dt><b>cols</b>=<i>integer</i></dt> 
<dd>Maximum number of columns to load <br/> Default: <i>100</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>d.rast.edit</i> program allows users to interactively edit cell category values in a raster map layer displayed to the graphics monitor using a mouse cursor.</p> <h3>Overview window</h3>
<p>An overview window shows the entire map with a red box showing the current editing region. The edit window shows the cells within the selected area. Click on a new spot on the overview window to move the editing area.</p> <h3>Raster cell editing</h3>
<p>Cell editing is done using the mouse cursor to indicate the cell(s) on the displayed raster map that are to be edited.</p>
<p>To change the value of a cell put the new value to use in the &quot;New value&quot; box at the bottom left of the edit window. A value of &quot;*&quot; indicates a NULL value should be used.</p>
<p><b>Important:</b> the new value in the &quot;New value&quot; box must be confirmed with ENTER, otherwise it is not yet active.</p> <h3>Saving the edited map</h3>
<p>To save the edited map, the &quot;File&quot; menu contains the entry <b>Save</b>. To leave <i>d.rast.edit</i>, use <b>Exit</b> in the menu.</p> <h3>Map pan with arrow keys</h3>
<p>The map can be shifted using the arrow keys on the keyboard.</p> <h2>NOTES</h2>
<p>There is no &quot;undo&quot; command nor way to exit edit mode without saving changes to the output map.</p>
<p>A raster mask in place will be respected both when reading the original raster map layer and when writing the new raster map layer, so any edits to the masked areas will be ignored.</p> <h3>Geographic Region Concerns</h3>
<p><i>d.rast.edit</i> reads the region definition for the raster map layer being edited from its internal cell header file. The new, edited copy of the raster layer will be created with the same resolution and region dimensions.</p>
<p>The primary bane of the <i>d.rast.edit</i> program involves large map layers with lots of rows and columns) and/or slow computers, since the program must read and write raster map layers row by row for the full size of the map layer as dictated by its region size and resolution. (The current region settings of north, south, east, and west will not limit the size of the edited copy of the map layer, since by use of the overview selection these values may change several times during the editing session).</p> <h2>EXAMPLE</h2>
<p>Editing raster values in a LiDAR DEM, North Carolina sample data: <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
# pan to area of interest and edit raster cells (I used &quot;102&quot; as value to modify cells
# Use:  File &gt; Save to save
# then: File &gt; Exit
d.rast.edit input=elev_lid792_1m output=elev_lid792_1m_modified
# comparison of raster statistics
# original stats, note the min value
r.univar -g elev_lid792_1m
# modified map stats, note the min value
r.univar -g elev_lid792_1m_modified
</pre><p><i>Figure: Editing of pixels in an elevation raster map using d.rast.edit</i></p> <h2>TODO</h2>
<p><i>d.rast.edit</i> should not create a new raster map layer if the user makes no cell edits while running the program and leaving it without saving.</p>
<p>It would be nice to incorporate a scrollable version of <i></i> <i>d.legend</i> <i></i> (such that one could see a label legend for files with many categories on a standard size sub-frame). It would be even nicer to be able to select the category values from a graphical legend when editing cell values (thereby saving a trip to the text frame to type in the new value).</p>
<p>Perhaps method(s) for multiple or mass cell edits would be useful. This could be done by providing modes in which the user may:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>edit a block of cells to a given value by drawing a box;</dd> 
<dt><b>2</b></dt> 
<dd>be able to choose a given value which is automatically used as the new value on each cell chosen until a different value is desired.</dd>
</dl>
<p>There is no user-interrupt handling. This could leave files in .tmp or (rarely) result in half-baked raster maps. The original file would survive unscathed by an interrupt at most any point in execution. Beware of exiting the program by means other than using <i>exit</i> on the <i>Main Menu</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rast.arrow,</i> <i>d.rast.num,</i> <i>wxGUI.rdigit</i> <i></i></p> <h2>AUTHORS</h2>
<p>Tcl/Tk (2007) and wxPython versions (2008): Glynn Clements <br/> Replaces Xdriver version in C by Chris Rewerts, April 1991, Agricultural Engineering, Purdue University</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rast.edit source code (history)</p>
<p>Latest change: Wednesday Feb 12 23:02:46 2025 in commit: 9c1146064f7c3c21fb0746063fa8bd2cdf4633cb</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
