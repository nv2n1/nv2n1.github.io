---
title: "g.gui.rdigit(1)"
name: "g-gui-rdigit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-rdigit/"
description: "g.gui.rdigit – Interactive editing and digitizing of raster maps."
---

<p><i></i><b>g.gui.rdigit</b> - Interactive editing and digitizing of raster maps.</p> <h2>KEYWORDS</h2>
<p>general, GUI, raster, editing, digitizer</p> <h2>SYNOPSIS</h2>
<p>g.gui.rdigit g.gui.rdigit --help g.gui.rdigit [create=name] [base=name] [type=string] [edit=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>create</b>=<i>name</i></dt> 
<dd>Name of new raster map to create <br/> Name for output raster map</dd> 
<dt><b>base</b>=<i>name</i></dt> 
<dd>Name of base raster map</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> Default: <i>CELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>edit</b>=<i>name</i></dt> 
<dd>Name of existing raster map to edit <br/> Name of input raster map</dd>
</dl><h2>KEYWORDS</h2>
<p>display, GUI, raster, editing, digitizer</p> <h2>DESCRIPTION</h2>
<p><b>Raster Digitizer</b> is a simple tool to quickly draw lines, areas, and circles and save these features in a raster map. It is accessible from the Map Display toolbar (from the combo box on the right).</p>
<p><i>Raster Digitizer</i> currently allows you to:</p> <ul> <li>draw polygons, lines and points</li> <li>set category value of the feature you are drawing</li> <li>set feature width (width of currently digitized line or diameter of a digitized point in map units)</li> <li>create a new raster from scratch or from an already existing raster</li> <li>undo edits and save edits before leaving the digitizer</li>
</ul> <p>The typical workflow includes these steps:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Set computational region as needed.</dd> 
<dt><b>2</b></dt> 
<dd>Switch to Raster Digitizer and select a map to create. Select either a new raster or create a new raster from existing raster, also select raster type (CELL, FCELL, DCELL)</dd> 
<dt><b>3</b></dt> 
<dd>Specify category value and width <i>before</i> drawing a feature</dd> 
<dt><b>4</b></dt> 
<dd>Specify digitizing tool (area, line, point)</dd> 
<dt><b>5</b></dt> 
<dd>Start digitizing and when you want to finish area or line, <i>use right click</i></dd> 
<dt><b>6</b></dt> 
<dd>Change color of temporary overlay depending on your needs</dd> 
<dt><b>7</b></dt> 
<dd>Set different category and repeat</dd> 
<dt><b>8</b></dt> 
<dd>At any point you can use <i>Undo</i> or <i>Save</i></dd> 
<dt><b>9</b></dt> 
<dd>If existing raster is used for the new raster, digitized areas will respect the color table, but you can always set different color table.</dd>
</dl> <h2>NOTES</h2>
<p>Raster Digitizer respects computational region including the currently set resolution.</p> <h2>EXAMPLES</h2>
<p>In the following figures we start with elev_lid792_1m raster map in North carolina sample dataset and digitize two buildings, one rectangular and one with circular footprint. Both buildings have the roof level at 130 m. We set the width when digitizing the point to 50 meters which results in the building having 50 m in diameter. When we are done with digitizing, we save the result and explore cast shadows of the buildings with r.sun module: <br/>
</p>
<pre>g.region raster=elev_lid792_1m
# now create elev_edited raster by digitizing and save
r.slope.aspect elevation=elev_edited slope=elev_slope aspect=elev_aspect
r.sun elevation=elev_edited aspect=elev_aspect slope=elev_slope beam_rad=beam day=172 time=6
</pre><p><i>Figure: Steps to digitize new buildings on elev_lid792_1m raster map.</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components,</i> <i>r.in.poly (backend of digitizer),</i> <i>g.gui.vdigit</i> <i></i></p> <h2>AUTHORS</h2>
<p>Anna Petrasova, NCSU GeoForALL Laboratory <br/> Tomas Zigo (standalone module)</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Raster Digitizer source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
