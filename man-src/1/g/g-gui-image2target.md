---
title: "g.gui.image2target(1)"
name: "g-gui-image2target"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-image2target/"
description: "g.gui.image2target – Georectifies a map and allows managing Ground Control Points for 3D correction."
---

<p><i></i><b>g.gui.image2target</b> - Georectifies a map and allows managing Ground Control Points for 3D correction.</p> <h2>KEYWORDS</h2>
<p>imagery, GUI, aerial, photo, georectification, geometry, GCP</p> <h2>SYNOPSIS</h2>
<p>g.gui.image2target g.gui.image2target --help g.gui.image2target [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>GCP Manager</b> is a <i>wxGUI</i> extension which allows the user to create, edit, and manage Ground Control Points. It is available from the menu &quot;File | Manage Ground Control Points&quot;.</p>
<p>The <b>GCP Manager</b> provides an interactive graphical interface to manage and analyze Ground Control Points. A backup copy of the initial POINTS file is always maintained and updated only on request (Save GCPs to POINTS file). This guarantees that accidental changes are not permanent and can be undone by reloading the Ground Control Points.</p>
<p>The GCP Manager must be started in the target project, not in the source project (project used to be called location).</p>
<p>The GCP Manager is structured into three panels:</p> <ul> <li>The topmost panel shows a list of Ground Control Points. Tools to manipulate and analyze GCPs are provided in the toolbar. This panel can be moved out of the GCP manager window by either dragging with the caption or by clicking on the pin button on the right in the caption. This panel can also be placed below the map displays by dragging.</li> <li>The two panels in the lower part are used for map and GCP display, the left pane showing a map from the source project and the right pane showing a reference map from the target project. Numbered Ground Control Points are shown on both map displays.</li>
</ul> <h3>Components of the GCP Manager</h3>
<p><i>Toolbars</i></p>
<p>Two toolbars are provided with the GCP Manager, one for managing the map displays and one for managing the GCP list.</p>
<p><i>List of ground control points</i></p>
<p>The list of Ground Control Points can be sorted by clicking on a column header. Clicking on a column header will sort the GCPs ascending, a second click on the same column will sort the GCPs descending. Overall RMS error and individual RMS errors of all points are often improved if the GCP with the highest RMS error is adjusted. Individual coordinates can be edited by double-clicking on a row.</p>
<p>The first column holds a checkbox and displays the point number. A GCP is only used for RMS error calculation and georectification if its checkbox on the left is checked. Uncheck to deactivate a GCP (mark as unused GCP).</p>
<p><i>Two panels for map display</i></p>
<p>The left panel is used to display a map from the source project, the right panel to display a map from the target project. Zooming in and out is always possible with the mouse wheel and done for each map canvas separately.</p>
<p>GCPs are displayed in different colors, depending on whether a GCP has a high RMS error, is currently unused or is currently selected. Optionally, currently unused GCPs are not shown on the map display.</p>
<p><i>Statusbar</i></p>
<p>At the bottom of the GCP Manager is a statusbar providing several functions. The default is set to <i>Go to GCP No.</i> (see also below). Typing a number or using the up/down arrows will center the maps on the given GCP, useful with a high zoom.</p> <h3>GCP Map Display Toolbar</h3>
<dl> 
<dt>  <i>Display map</i></dt> 
<dd>Displays maps for source and target canvas and re-renders any layers that have changed since the last time the display was updated.</dd> 
<dt>  <i>Re-render map</i></dt> 
<dd>Re-renders both source and target canvas regardless of whether they have changed or not.</dd> 
<dt>  <i>Erase display</i></dt> 
<dd>Erases both source and target canvas to a white background.</dd> 
<dt>  <i>Define GCP (Ground Control Points)</i></dt> 
<dd>On left mouse click, coordinates are defined for the currently selected GCP.</dd> 
<dt>  <i>Pan</i></dt> 
<dd>Interactive selection of a new center of view in the active display monitor. Drag the pan cursor while pressing the left mouse button to pan. Alternatively left-click on the new center. Panning changes the location of the region displayed but not the size of the area displayed or the resolution.</dd> 
<dt>  <i>Zoom in</i></dt> 
<dd>Interactive zooming with the mouse in the active map canvas (source or target). Drawing a box or just a left click with the mouse and zoom-in cursor causes the display to zoom in so that the area defined by the box fills the display. The map resolution is not changed. Clicking with the zoom-in cursor causes the display to zoom in by 30%, centered on the point where the mouse is clicked. Zooming changes the display region extents (both size and location of area displayed).</dd> 
<dt>  <i>Zoom out</i></dt> 
<dd>Interactive zooming with the mouse in the active map canvas (source or target). Drawing a box or just a left click with the mouse and zoom-out cursor causes the display to zoom out so that the area displayed shrinks to fill the area defined by the box. The map resolution is not changed. Clicking with the zoom-out cursor causes the display to zoom out by 30%, centered on the point where the mouse is clicked. Zooming changes the display region extents (both size and location of area displayed).</dd> 
<dt>  <i>Adjust display zoom</i></dt> 
<dd>Source and target display are adjusted by using the current GCPs for coordinate transformation:</dd> 
<dt><i>Adjust source display to target display</i> </dt> 
<dd>The extents of the source display are adjusted to the current extents of the target display.</dd> 
<dt><i>Adjust target display to source display</i> </dt> 
<dd>The extents of the source display are adjusted to the current extents of the target display.</dd> 
<dt><i>Set active map canvas</i></dt> 
<dd>Sets the currently active map canvas (source or target). Click to set active map canvas for <i>Return to previous zoom</i> or <i>Zoom to extent of currently displayed map</i>. Alternatively, move the mouse over the map canvas to be used as active canvas.</dd> 
<dt>  <i>Return to previous zoom</i></dt> 
<dd>Returns to the previous zoom extent. Up to 10 levels of zoom back are maintained.</dd> 
<dt>  <i>Zoom to extent of currently displayed map</i></dt> 
<dd>Zoom to the extent of the currently displayed map in the active map canvas (source or target).</dd> 
<dt>  <i>Settings</i></dt> 
<dd>Shows a settings dialog for GCP management and display:</dd> 
<dt><i>Symbology</i></dt> 
<dd>Settings for map and GCP display:</dd> 
<dt><i>Highlight highest RMS error only</i></dt> 
<dd>Only the GCP with the highest RMS error will be displayed in a different colour, both in the list of GCPs and the GCP Map Display.</dd> 
<dt><i>Factor for RMS error threshold = M + SD * factor:</i></dt> 
<dd>All GCPs with an RMS error larger than mean RMS + RMS standard deviation * this factor will be displayed in a different colour, both in the list of GCPs and the GCP Map Display. As a rule of thumb, GCPs with an RMS error larger than <i>M + SD * 2</i> are most probably wrong. GCPs with an RMS error larger than <i>M + SD * 1</i> are worth closer inspection. This option is only available if <i>Highlight highest RMS error only</i> is unchecked.</dd> 
<dt><i>Color</i></dt> 
<dd>Set the color for GCPs on the GCP Map Display.</dd> 
<dt><i>Color for high RMS error</i></dt> 
<dd>Set the color for GCPs with a high RMS error on the GCP Map Display.</dd> 
<dt><i>Color for selected GCP</i></dt> 
<dd>Set the color for the currently selected GCP on the GCP Map Display.</dd> 
<dt><i>Show unused GCPs</i></dt> 
<dd>If unchecked, unused GCPs will not be shown on the GCP Map Display.</dd> 
<dt><i>Color for unused GCPs</i></dt> 
<dd>Set the color for unused GCPs on the GCP Map Display.</dd> 
<dt><i>Symbol size</i></dt> 
<dd>Set the symbol size for GCPs on the GCP Map Display.</dd> 
<dt><i>Line width</i></dt> 
<dd>Set the line width for GCPs on the GCP Map Display.</dd> 
<dt><i>Select source map to display</i></dt> 
<dd>Select a source map for the left pane of the GCP Map Display.</dd> 
<dt><i>Select target map to display</i></dt> 
<dd>Select a target map for the right pane of the GCP Map Display.</dd> 
<dt><i>Rectification</i></dt> 
<dd>Settings for georectification:</dd> 
<dt><i>Select rectification method</i></dt> 
<dd>Set the polynomial order for georectification. This order will also be used for RMS error calculation.</dd> 
<dt><i>Clip to computational region in target project</i></dt> 
<dd>Clip raster maps to the current computational region in the target project when georectifying.</dd> 
<dt><i>Extension for output maps</i></dt> 
<dd>Change the extension for output map names when doing the actual georectification.</dd> 
<dt>  <i>Show Help</i></dt> 
<dd>Show help page for the GCP Manager.</dd> 
<dt>  <i>Quit</i></dt> 
<dd>Quit the GCP Manager.</dd>
</dl> <h3>Toolbar for the GCP list</h3>
<dl> 
<dt>  <i>Save GCPs to POINTS file</i></dt> 
<dd>The current list of GCPs is saved to the imagery group’s POINTS file and to a backup copy.</dd> 
<dt>  <i>Add new GCP</i></dt> 
<dd>Adds a new Ground Control Point to the list and selects it for editing.</dd> 
<dt>  <i>Delete selected GCP</i></dt> 
<dd>Deletes the currently selected GCP from the list.</dd> 
<dt>  <i>Clear selected GCP</i></dt> 
<dd>Resets all coordinates of the currently selected GCP to 0 (zero).</dd> 
<dt>  <i>Reload GCPs from POINTS file</i></dt> 
<dd>Reloads GCPs from the imagery group’s POINTS file.</dd> 
<dt>  <i>Recalculate RMS error</i></dt> 
<dd>Recalculates forward and backward RMS error for all GCP marked for use (activated checkbox in first row).</dd> 
<dt>  <i>Georectify</i></dt> 
<dd>Uses <i>i.rectify</i> to georectify all images in the source imagery group.</dd>
</dl> <h3>GCP Map Display Statusbar</h3>
<p>The GCP map display statusbar is similar to the statusbar in the regular GRASS map display with two differences, <i>Go to</i> has been replaced with <i>Go to GCP No.</i> and <i>Projection</i> has been replaced with <i>RMS error</i>.</p>
<p>If <i>Go to GCP No.</i> is selected, a GCP number can be given in the left side of the statusbar and the source and target map canvas will be centered on the given GCP. Clicking on the map canvas will update coordinates for this GCP.</p>
<p>If <i>RMS error</i> is selected, the overall forward and backward RMS error is displayed.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p><i></i> <i>i.rectify,</i> <i>m.transform,</i> <i>v.rectify</i> <i></i></p>
<p>See also video tutorials on GRASS Wiki.</p> <h2>AUTHORS</h2>
<p>Markus Metz <br/> <i>Based on the Georectifier (GRASS 6.4.0)</i> by Michael Barton <br/> Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI GCP Manager source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
