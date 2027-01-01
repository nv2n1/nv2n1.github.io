---
title: "wxGUI(1)"
name: "wxgui"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui/"
description: "wxGUI is a native Graphical User Interface (GUI) for GRASS. Its main features include displaying geographical data in 2D and 3D, calling GRASS modules, and interacting with data."
---

<p><b>wxGUI</b> is a native <i>Graphical User Interface</i> (GUI) for GRASS. Its main features include displaying geographical data in 2D and 3D, calling GRASS modules, and interacting with data.</p> <h3>Overview</h3>
<p>The GUI is composed of <i>three</i> main components:</p> <ul> <li>The <b>Layer Manager</b> includes map layer management, integrated command-line prompt, and command output window tab.</li> <li>The <b>Map Display Window</b> integrates basic tools for zooming, panning, data querying, and map elements (north arrows, barscale, etc.). Each display window is associated with its own set of map layers in the layer manager. The user may start multiple map displays during a session. The map layers for each display are grouped under different tabs in the Layer Manager.</li> <li>Module dialogs enable running GRASS modules that can be searched and launched via Tools tab.</li>
</ul> <h3>Layer Manager</h3>
<p>The <i>Layer Manager</i> provides an interactive graphical interface for creating and managing GRASS displays. There is a toolbar to manage displayed map layers, a layer tree frame in which map layers for display are organized, a command output window tab, and interactive command line prompt. On Linux and Windows platforms, the layer manager also has a menu bar with a set of pull-down menus for all GRASS functions (analysis, file I/O, GIS configuration and management); on a Mac, the GRASS functions menu is at the top of the screen. <br/> Figure: Layer Manager screenshot on Ubuntu</p>
<p>The top left button of the toolbar opens a new <i>Map Display</i> <i>Window</i>. Each map display has a unique set of layers to display and region settings. Other toolbar buttons add layers of different types for display in the selected map display window. There are additional buttons for saving or opening workspace file, and others.</p>
<p>Map layers are listed in the window frame below the toolbar. Layers can include raster and vector maps, vector labels, and commands (where any GRASS command can be written). Layers are displayed as arranged in the layer tree: the bottom layer is displayed first and the top layer is displayed last, as if the layers were a series of stacked overlays.</p>
<p>The check box to the left of each layer makes it active or inactive for display. Only active layers are displayed/redisplayed when the display button is pressed. Layers can be organized into groups; entire groups can be activated or deactivated for display. Layer tree composition can be saved to a workspace file and opened in subsequent sessions, restoring all layers and their display options.</p>
<p>A right mouse click on a layer or left clicking the button to the right of the layer opens a dropdown menu with options to remove or rename the layer (not the actual map), change its display properties (d.rast and d.vect options such as color, symbol, etc.), show its metadata (r.info, v.info) or attributes, if applicable.</p>
<p>A left mouse double click on a layer opens GUI for its display options These options are those for the d.* command for each layer type (d.rast, d.vect, or d.grid, for example).</p> <h3>Layer Manager Toolbar</h3>
<dl> 
<dt>  <i>Start new map display</i></dt> 
<dd>Opens a new map display and creates empty layer tree tab in Layer Manager.</dd> 
<dt>  <i>Create new workspace</i></dt> 
<dd>Removes all layers from the layer tree and creates a new, empty tree where new layers can be added.</dd> 
<dt>  <i>Open existing workspace file</i></dt> 
<dd>Opens an previously saved workspace file, containing a set of display layers and their option settings.</dd> 
<dt>  <i>Save current workspace to file</i></dt> 
<dd>Saves current set of layers and their options to a workspace file.</dd> 
<dt>  <i>Load map layers into workspace</i></dt> 
<dd>Loads selected raster or vector maps into current layer tree.</dd> 
<dt>  <i>Add raster map layer</i></dt> 
<dd>Adds raster map to layer tree, see <i>d.rast</i>.</dd> 
<dt>  <i>Add various raster map layers (RGB, HIS, shaded relief...)</i></dt> 
<dd>Opens a dropdown menu that allows user to select to:</dd> 
<dt>  <i>Add 3D raster map layer</i></dt> 
<dd>Adds 3D raster map to layer tree.</dd> 
<dt>  <i>Add RGB raster layer</i></dt> 
<dd>Combines and displays three raster maps defined as red, green, and blue channels to create an RGB color map, see <i>d.rgb</i>.</dd> 
<dt>  <i>Add HIS raster layer</i></dt> 
<dd>Combines and displays two or three raster maps defined as hue, intensity, and (optionally) saturation channels to create a color map, see <i>d.his</i>.</dd> 
<dt>  <i>Add shaded relief raster map layer </i></dt> 
<dd>Adds shaded relief raster map layer, see <i>r.relief</i> and <i>d.shade</i>.</dd> 
<dt>  <i>Add raster arrows layer</i></dt> 
<dd>Adds map of raster cells with directional arrows drawn. Arrow direction and length are determined by separate aspect/directional map and (optional) slope/intensity map, see <i>d.rast.arrow</i>.</dd> 
<dt>  <i>Add raster numbers layer</i></dt> 
<dd>Adds map of raster cells with numbers representing the cell values, see <i>d.rast.num</i>.</dd> 
<dt>  <i>Add vector map layer</i></dt> 
<dd>Adds a vector map layer, see <i>d.vect</i>.</dd> 
<dt>  <i>Add various vector map layers (thematic, chart...)</i></dt> 
<dd>Opens a dropdown menu that allows user to select to:</dd> 
<dt>  <i>Add thematic area (choropleth) map layer (for all vector types)</i></dt> 
<dd>Adds layer for thematic display values from a numeric attribute column associated with a vector map. Options include: thematic display type (graduated colors or point sizes), methods for creating display intervals, SQL query of attribute column to limit vector objects to display, control of point icon types and sizes, control of thematic color schemes, creation of legend for thematic map, and saving the results of thematic mapping to a ps.map instructions file for later printing, see <i>d.vect.thematic</i>.</dd> 
<dt>  <i>Add thematic chart layer (for vector points)</i></dt> 
<dd>Adds layer in which pie or bar charts can be automatically created at vector point locations. Charts display values from selected columns in the associated attribute table. Options include: chart type, layer and attributes to chart, chart colors, and chart size (fixed or based on attribute column), see <i>d.vect.chart</i>.</dd> 
<dt>  <i>Add group</i></dt> 
<dd>Adds an empty group. Layers can then be added to the group.</dd> 
<dt>  <i>Add grid or vector labels overlay</i></dt> 
<dd>Opens a dropdown menu that allows user to select to:</dd> 
<dt>  <i>Add overlay grids and lines</i></dt> 
<dd>Adds layer to display regular grid see <i>d.grid</i></dd> 
<dt>  <i>Add labels layer for vector objects (from existing labels file)</i></dt> 
<dd>Add a layer of text from a labels file for vector objects created with the <i>v.label</i> module. A labels file can also be created with a text editor, see <i>d.labels</i>.</dd> 
<dt>  <i>Add geodesic line layer</i></dt> 
<dd>Add layer to display geodesic line for latitude/longitude projects only, see <i>d.geodesic</i></dd> 
<dt>  <i>Add rhumbline layer</i> </dt> 
<dd>Add layer to display rhumblines (for latitude/longitude projects only), see <i>d.rhumbline</i>.</dd> 
<dt>  <i>Add command layer</i></dt> 
<dd>Adds a layer in which a GRASS command or command list can be entered. For a command list use the semi-colon (&quot;;&quot;) symbol as a separator. For example: <br/> <pre>d.rast soils;d.rast -o roads;d.vect streams col=blue
    </pre> Note that when an option of the command contains spaces, you need to &quot;escape&quot; them with the backslash (’\’) character, for example: <br/> <pre>d.text text=Population\ density
    </pre> </dd> 
<dt>  <i>Delete selected layer</i></dt> 
<dd>Removes selected map layer or map layer group from layer tree.</dd> 
<dt>  <i>Edit vector maps</i></dt> 
<dd>Opens <i>vector digitizer</i> to allow editing selected vector map.</dd> 
<dt>  <i>Show attribute table</i></dt> 
<dd>Opens <i>attribute table manager</i> for selected vector map.</dd> 
<dt>  <i>Import raster or vector data</i></dt> 
<dd></dd> 
<dt>  <i>Import raster data</i></dt> 
<dd>Import selected raster data into GRASS using <i>r.in.gdal</i> and load them into current layer tree.</dd> 
<dt>  <i>Link external raster data</i></dt> 
<dd>Link selected external raster data as GRASS raster maps (using <i>r.external</i>) and load them into current layer tree.</dd> 
<dt>  <i>Set raster output format</i></dt> 
<dd>Define external format for newly created raster maps (see <i>r.external.out</i> for details)</dd> 
<dt>  <i>Import vector data</i></dt> 
<dd>Import selected vector data into GRASS using <i>v.in.ogr</i> and load them into current layer tree.</dd> 
<dt>  <i>Link external vector data</i></dt> 
<dd>Link selected external vector data as GRASS vector maps (using <i>v.external</i>) and load them into current layer tree.</dd> 
<dt>  <i>Set vector output format</i></dt> 
<dd>Define external format for newly created vector maps (see <i>v.external.out</i> for details)</dd> 
<dt>  <i>Raster Map Calculator</i></dt> 
<dd>Launches Raster Calculator GUI front-end for <i>r.mapcalc</i>.</dd> 
<dt>  <i>Graphical Modeler</i></dt> 
<dd>Launches <i>graphical</i> <i>modeler</i> to create models and run them.</dd> 
<dt>  <i>Georectifier Tool</i></dt> 
<dd>Launches <i>GCP</i> <i>Manager</i> to create, edit, and manage Ground Control Points.</dd> 
<dt>  <i>Cartographic Composer</i></dt> 
<dd>Launches <i>Cartographic</i> <i>Composer</i> to create interactively hardcopy map outputs.</dd> 
<dt>  <i>Show GUI settings</i></dt> 
<dd>Opens dialog to change GUI settings.</dd> 
<dt>  <i>Show help</i></dt> 
<dd>Opens GRASS manual.</dd>
</dl> <h3>Map Display Window</h3>
<p>The map display window includes toolbar that can be docked and undocked from the window, a map canvas where a map composition of one or more layers is displayed, and a statusbar with information about the geographic region of the maps displayed. <br/> Figure: Map Display screenshot on Ubuntu</p>
<p>Each Map Display Window has a unique layer tree (in the layer manager) and geographic <i>region</i> setting. At the top of the window is a toolbar with buttons to manage the map in the display (render, erase, zoom and pan), for query and and analysis (distance measurement, profile, and histogram creation), to overlay map elements onto the display (scale, north arrow, legend, and custom text), and to export or print the display.</p>
<p>In the statusbar, the user can choose to display the geographic coordinates under the cursor, current geographical region extent, computational region (including graphical visualization in map display), map display geometry (number of rows, columns, resolution) and map scale. Checking the <i>render</i> button in the statusbar will cause the map display to update automatically any time a map is added to, removed from, or changed in its layer tree.</p>
<p>It is important to note that zooming in any display will have <i>no</i> effect on the ’computational region’ setting (set with <i>g.region</i>). Only by selecting the ’Set current region to match display’ item in the zoom menu (in the map display toolbar) will the current display extents be copied to the computational region extents.</p> <h3>Map Display Toolbar</h3>
<dl> 
<dt>  <i>Re-render display</i></dt> 
<dd>Re-renders all active map layers regardless of whether they have changed or not, see <i>d.redraw</i>.</dd> 
<dt>  <i>Erase display</i></dt> 
<dd>Erases the currently selected map display to a white background, see <i>d.erase</i>.</dd> 
<dt>  <i>Pointer</i></dt> 
<dd>Select arrow cursor for map display.</dd> 
<dt>  <i>Select features from vector map</i></dt> 
<dd>Interactively select features from given vector map. Selection can be stored to a new vector map, see <i>v.what</i> and <i>v.extract</i>.</dd> 
<dt>  <i>Query raster/vector maps</i></dt> 
<dd>Query selected raster, RGB raster (all three map channels will be queried), or vector map(s) using the mouse. Map(s) must be selected before query. Vector charts and thematic vector maps cannot be queried. The results of the query will be displayed in a dialog. See <i>r.what, v.what</i>.</dd> 
<dt>  <i>Pan</i></dt> 
<dd>Interactive selection of a new center of view in the active display monitor. Drag the pan cursor while pressing the left mouse button to pan. Panning changes the location of the region displayed but not the size of the area displayed or the resolution. Panning does <i>not</i> affect the computational region for other GIS processes, see <i>g.region</i>.</dd> 
<dt>  <i>Zoom in</i></dt> 
<dd>Interactive zooming with the mouse in the active display monitor. Drawing a box or just click with the mouse (left button) and zoom-in cursor causes the display to zoom in so that the area defined by the box fills the display. The map resolution is not changed. Clicking with the zoom-in cursor causes the display to zoom in by 30%, centered on the point where the mouse is clicked. Zooming resets the display region extents (both size and location of area displayed). It does <i>not</i> affect the computational region for other GIS processes, see <i>g.region</i>.</dd> 
<dt>  <i>Zoom out</i></dt> 
<dd>Interactive zooming with the mouse in the active display monitor. Drawing a box or just click with the mouse (left button) and zoom-out cursor causes the display to zoom in so that the area displayed shrinks to fill the area defined by the box. The map resolution is not changed. Clicking with the zoom-out cursor causes the display to zoom out by 30%, centered on the point where the mouse is clicked. Zooming resets the display region extents (both size and location of area displayed). It does <i>not</i> affect the computational region for other GIS processes, see <i>g.region</i>.</dd> 
<dt>  <i>Zoom to selected map(s)</i></dt> 
<dd>Set zoom extent based on selected raster or vector maps. Zooming resets the display region extents (both size and location of area displayed). It does <i>not</i> affect the computational region for other GIS processes, see <i>g.region</i>.</dd> 
<dt>  <i>Zoom to computational region extent</i></dt> 
<dd>Set zoom extent based on the current computational region extent, see <i>g.region</i>.</dd> 
<dt>  <i>Return to previous zoom</i></dt> 
<dd>Returns to the previous zoom extent. Up to 10 levels of zoom back are maintained, see <i>g.region</i>.</dd> 
<dt>  <i>Various zoom options</i></dt> 
<dd>Opens a dropdown menu that allows user to:</dd>
</dl> <ul> <li><i>Zoom to default region</i></li> <li><i>Zoom to saved region</i>. Zooms to previously saved named region.</li> <li><i>Set computational region extent from display.</i> The computational region (the mapset’s WIND file) is set to match the current display extent (does not change the resolution), see <i>g.region</i>.</li> <li><i>Set computational region extent interactively.</i> The computational region is set simply by drawing a box with the left mouse button on Map Display.</li> <li><i>Set computational region from named region</i>. This option doesn’t affect display zoom.</li> <li><i>Save display geometry to named region</i></li> <li><i>Save computational region to named region</i></li>
</ul> <dl> 
<dt>  <i>Analyze menu</i></dt> 
<dd>Opens a dropdown menu with:</dd> 
<dt>  <i>Measure distance</i></dt> 
<dd>Interactive measurement of lengths defined with the mouse. The length of each segment and the cumulative length of all segments measuered is displayed in the command output window frame. Lengths are measured in the current measurement unit. Double-click to switch off measuring.</dd> 
<dt>  <i>Measure area</i></dt> 
<dd>Interactive measurement of area defined with the mouse. Area is measured in the current measurement unit. Double-click to switch off measuring.</dd> 
<dt>  <i>Profile surface map</i></dt> 
<dd>Interactively create profile of a raster map. Profile transect is drawn with the mouse in map display. The profile may be of the displayed map or a different map. Up to three maps can be profiled simultaneously.</dd> 
<dt>  <i>Create bivariate scatterplot of raster maps</i></dt> 
<dd>Interactively create bivariate scatterplot of raster maps.</dd> 
<dt>  <i>Create histogram of raster map</i></dt> 
<dd>Displays histogram of selected raster map or image in new window.</dd> 
<dt>  <i>Create histogram with d.histogram</i></dt> 
<dd>Displays histogram of selected raster map or image in new window, see <i>d.histogram</i>.</dd> 
<dt>  <i>Vector network analysis tool</i></dt> 
<dd>See tool’s manual page.</dd> 
<dt>  <i>Add overlay</i></dt> 
<dd>opens a dropdown menu that allows user to</dd> 
<dt>  <i>Add raster map legend</i></dt> 
<dd>Adds layer to display with legend of selected raster map, see <i>d.legend</i>.</dd> 
<dt>  <i>Add scalebar</i></dt> 
<dd>Adds layer to display a scalebar. Options include scalebar placement (using screen coordinates or a mouse), scalebar format, and scalebar colors, see <i>d.barscale</i>.</dd> 
<dt>  <i>Add north arrow</i></dt> 
<dd>Adds layer to display a north arrow. Options include north arrow placement (using screen coordinates or a mouse), north arrow style and color, see <i>d.northarrow</i>.</dd> 
<dt>  <i>Add text layer</i></dt> 
<dd>Adds layer to display a line of text using default GRASS font (selected with <i>d.font</i>). Options include: text placement (screen coordinates); and text size, bolding, and color, see <i>d.text</i>.</dd> 
<dt>  <i>Save display to graphic file</i></dt> 
<dd>Save the visible image in map display to different raster graphic formats.</dd> 
<dt>  <i>Print map</i></dt> 
<dd>Prints map on system native printer or PostScript device; saves visible map display (including PostScript text and labels) to PDF or EPS file.</dd> 
<dt><i>Map display mode</i></dt> 
<dd>Opens a dropdown menu for selecting different display mode</dd> 
<dt><i>2D view</i></dt> 
<dd>Normal GIS display. All active layers are composited and displayed in 2D mode.</dd> 
<dt><i>3D view</i></dt> 
<dd>Experimental replacement for NVIZ. Displays all active layers in 3D perspective using OpenGL. A new control panel opens to manage the 3D view. 3D view can be zoomed, panned, rotated, and tilted. The vertical exaggeration of rasters and 3D vectors can be set. Various color and lighten settings are possible. Not yet functional for Windows platforms</dd> 
<dt><i>Vector digitizer</i></dt> 
<dd>Puts display into vector digitizing mode and opens a new digitizing toolbar. The user can digitize a new vector map or edit an existing map.</dd> 
<dt><i>Raster digitizer</i></dt> 
<dd>Puts display into raster digitizing mode and opens a new digitizing toolbar. The user can digitize a new raster map or edit an existing map.</dd>
</dl> <h3>Keyboard short-cuts</h3> <h3>Layer Manager</h3>
<dl> 
<dt>Ctrl+Tab</dt> 
<dd>Switch ’Layers’ and ’Console’ tab</dd> 
<dt>Ctrl+Q</dt> 
<dd>Quit</dd> 
<dt>Ctrl+R</dt> 
<dd>Render map in all map displays <b>Workspace</b></dd> 
<dt>Ctrl+N</dt> 
<dd>Create new workspace</dd> 
<dt>Ctrl+O</dt> 
<dd>Load workspace from file</dd> 
<dt>Ctrl+S</dt> 
<dd>Close workspace <b>Layers</b></dd> 
<dt>Ctrl+Shift+L</dt> 
<dd>Add multiple raster or vector map layers to current map display</dd> 
<dt>Ctrl+Shift+R</dt> 
<dd>Add raster map layer to current map display</dd> 
<dt>Ctrl+Shift+V</dt> 
<dd>Add vector map layer to current map display</dd> 
<dt>Ctrl+W</dt> 
<dd>Close current map display <b>Console</b></dd> 
<dt>Tab</dt> 
<dd>Show command tooltips</dd> 
<dt>Esc</dt> 
<dd>Hide command tooltips</dd> 
<dt>Ctrl+Space</dt> 
<dd>Show auto-complete suggestions</dd> 
<dt>Up/Down</dt> 
<dd>List command history</dd> 
<dt>Enter</dt> 
<dd>Run command</dd> 
<dt>Ctrl++</dt> 
<dd>Increase font size (numerical keyboard plus key)</dd> 
<dt>Ctrl+-</dt> 
<dd>Decrease font size (numerical keyboard minus key)</dd> 
<dt>Ctrl+mouse wheel</dt> 
<dd>Increase or decrease font size</dd>
</dl> <h3>Map Display</h3>
<dl> 
<dt>F11</dt> 
<dd>Fullscreen mode (toggle on/off)</dd> 
<dt>Ctrl+W</dt> 
<dd>Close map display</dd> 
<dt>Ctrl+R</dt> 
<dd>Render map (re-renders map)</dd> 
<dt>F5</dt> 
<dd>Render map (re-renders map)</dd> 
<dt>F6</dt> 
<dd>Enable/disable auto-rendering map (re-renders map)</dd>
</dl> <h3>Starting the GUI from command line</h3>
<p>By default, the GUI is always started, but if only the command line (shell) is running, the GUI can be also started manually using: <br/>
</p>
<pre>g.gui
</pre>
<p>If the wxGUI is not the default user interface, it can defined as default by typing at the GRASS command line: <br/>
</p>
<pre>g.gui -d wxpython
</pre>
<p>Alternatively, it may be defined in the main configuration file ($HOME/.grass8/rc on GNU/Linux and macOS, %APPDATA%\Roaming\GRASS8\rc on MS Windows) using the GUI variable set to wxpython (GUI: wxpython) or by the environmental variable GRASS_GUI. To start with a previously saved workspace file: <br/>
</p>
<pre>g.gui workspace=file.gxw
</pre>
<p>The user can also start GRASS from the shell command line with the wxGUI specifying the --gui switch: <br/>
</p>
<pre>grass --gui
</pre>
<p>The GUI can be quit by selecting the ’File &gt; Quit GRASS’ menu item which gives options to close only GUI or to quit GRASS entirely if GRASS is running with a command line (a shell in a terminal application). Exiting the shell (typically by the exit command) ends the GRASS session including any running GUIs.</p> <h3>Background information</h3>
<p><b>wxGUI</b> is a native <i>Graphical User Interface</i> (GUI) for GRASS written in Python using wxPython library.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI components,</i> <i>wxGUI module dialogs,</i> <i>wxGUI toolboxes (menu customization)</i> <i></i></p>
<p>See also wxGUI wiki page (especially various video tutorials), and Quick wxGUI Tutorial.</p> <h2>AUTHORS</h2>
<p>Martin Landa, FBK-irst (2007-2008), Trento, Italy, and Czech Technical University in Prague, Czech Republic <br/> Michael Barton, Arizona State University, USA <br/> Daniel Calvelo Aros <br/> Jachym Cepicky <br/> Markus Metz, Germany <br/> Anna Kratochvilova, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Vaclav Petras, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Stepan Turek, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Matej Krejci, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Icons created by Robert Szczepanek, Poland (Git repository)</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
