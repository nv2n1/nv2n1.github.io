---
title: "g.gui.vdigit(1)"
name: "g-gui-vdigit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-vdigit/"
description: "g.gui.vdigit – Interactive editing and digitization of vector maps."
---

<p><i></i><b>g.gui.vdigit</b> - Interactive editing and digitization of vector maps.</p> <h2>KEYWORDS</h2>
<p>general, GUI, vector, editing, digitizer</p> <h2>SYNOPSIS</h2>
<p>g.gui.vdigit g.gui.vdigit --help g.gui.vdigit [-c] map=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Create new vector map if doesn’t exist</dd> 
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
<dd>Name of vector map to edit <br/> Or data source for direct OGR access</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>vector digitizer</b> is a <i>wxGUI</i> component intended for interactive editing and digitizing vector maps (see <i>v.edit</i> for non-interactive vector editing GRASS capabilities).</p>
<p>Note that only vector maps stored or generated in the <i>current</i> mapset can be opened for editing.</p>
<p>The digitizer allows editing of 2D vector features (points, lines, centroids, boundaries, and areas).</p>
<p>Vector features can be selected by mouse (bounding box or simply by mouse click, see select threshold in <i>Settings→General→Select threshold</i>), or by query (eg. by line length, see <i>Settings→Query Tool</i>).</p> <h3>STARTING THE DIGITIZER</h3>
<p>The vector digitizer can be launched from Map Display toolbar by selecting &quot;Digitize&quot; from <i>Tools</i> combobox. Vector map is selectable for editing from Digitizer toolbar (&quot;Select vector map&quot; combobox, note that only vector maps from the current layer tree in Layer Manager are listed). The vector digitizer can alternatively be activated from the contextual menu in the Layer Manager by selecting &quot;Start editing&quot; on selected vector map in the layer tree, or directly from the Layer Manager toolbar . The vector digitizer also can also be launched from the command line as a stand-alone application <i>g.gui.vdigit</i>.</p> <h3>CREATING A NEW VECTOR MAP</h3>
<p>A new vector map can be easily created from the digitizer toolbar by selecting &quot;New vector map&quot; in &quot;Select vector map&quot; combobox. A new vector map is created, added to the current layer tree in Layer Manager and opened for editing. &quot;Select vector map&quot; combobox in the digitizer toolbar also allows easily switching between vector maps to be edited.</p> <h3>EDITING AN EXISTING VECTOR MAP</h3>
<p>An existing vector map selected in the digitizer toolbar in the &quot;Select vector map&quot; combobox. This map is then opened for editing and added to the current layer tree in the <i>Layer Manager</i>. This &quot;Select vector map&quot; combobox in the digitizer toolbar also allows to easily switch between vector maps to be edited.</p> <h3>USING A RASTER BACKGROUND MAP</h3>
<p>In order to digitize from a raster map, simply load the map into the <i>Map Display</i> using the <i>Layer Manager</i>. Then start digitizing, see below for details.</p> <h3>USING A VECTOR BACKGROUND MAP</h3>
<p>The vector digitizer allows you to select a &quot;background&quot; vector map. Loading it within the digitizer is different from simply loading it via <i>Layer Manager</i> since direct interaction with single vector features then becomes possible. <br/> Vector features may be copied from the background map by &quot;Copy features from (background) vector map&quot; tool from the &quot;Additional tools&quot; of the digitizer toolbar. Newly digitized vector features are snapped in the given threshold to the features from the background map.</p> <h3>DIGITIZER TOOLBAR</h3>
<dl> 
<dt>  <i>Digitize new point</i></dt> 
<dd>Add new point to vector map and optionally define its attributes (Ctrl+P).</dd> 
<dt>  <i>Digitize new line</i></dt> 
<dd>Add new line to vector map and optionally define its attributes (Ctrl+L).</dd> 
<dt>  <i>Digitize new boundary</i></dt> 
<dd>Add new boundary to vector map and optionally define its attributes (Ctrl+B).</dd> 
<dt>  <i>Digitize new centroid</i></dt> 
<dd>Add new centroid to vector map and optionally define its attributes (Ctrl+C).</dd> 
<dt>  <i>Digitize new area</i></dt> 
<dd>Add new area (closed boundary and one centroid inside) to vector map and optionally define its attributes (Ctrl+A).</dd> 
<dt>  <i>Move vertex</i></dt> 
<dd>Move selected vertex of linear feature. Thus shape of linear feature is changed (Ctrl+G).</dd> 
<dt>  <i>Add vertex</i></dt> 
<dd>Add new vertex to selected linear feature (shape not changed) (Ctrl+V).</dd> 
<dt>  <i>Remove vertex</i></dt> 
<dd>Remove selected vertex from linear feature (Ctrl+X). Thus shape of selected feature can be changed.</dd> 
<dt>  <i>Edit line/boundary</i></dt> 
<dd>Edit selected linear feature, add new segments or remove existing segments of linear feature (Ctrl+E).</dd> 
<dt>  <i>Move feature(s)</i></dt> 
<dd>Move selected vector features (Ctrl+M.) Selection can be done by mouse or by query.</dd> 
<dt>  <i>Delete feature(s)</i></dt> 
<dd>Delete selected vector features (point, line, centroid, or boundary) (Ctrl+D). Selection can be done by mouse or by query.</dd> 
<dt>  <i>Delete areas(s)</i></dt> 
<dd>Delete selected vector areas (Ctrl+F). Selection can be done by mouse or by query.</dd> 
<dt>  <i>Display/update categories</i></dt> 
<dd>Display categories of selected vector feature (Ctrl+J). Category settings can be modified, new layer/category pairs added or already defined pairs removed.</dd> 
<dt>  <i>Display/update attributes</i></dt> 
<dd>Display attributes of selected vector feature (based on its category settings) (Ctrl+K). Attributes can be also modified. Same functionality is accessible from Main toolbar &quot;Query vector map (editable mode)&quot;.</dd> 
<dt>  <i>Additional tools</i></dt> 
<dd></dd>
</dl> <ul> <li><i>Break selected lines/boundaries at intersection</i> <br/> Split given vector line or boundary into two lines on given position (based on <i>v.clean</i>, tool=break).</li> <li><i>Connect two selected lines/boundaries</i> <br/> Connect selected lines or boundaries, the first given line is connected to the second one. The second line is broken if necessary on each intersection. The lines are connected only if distance between them is not greater than snapping threshold value.</li> <li><i>Copy categories</i> <br/> Copy category settings of selected vector feature to other vector features. Layer/category pairs of source vector features are appended to the target feature category settings. Existing layer/category pairs are not removed from category settings of the target features.</li> <li><i>Copy features from (background) vector map</i> <br/> Make identical copy of selected vector features. If a background vector map has been selected from the Layer Manager, copy features from background vector map, not from the currently modified vector map.</li> <li><i>Copy attributes</i> <br/> Duplicate attributes settings of selected vector feature to other vector features. New category(ies) is appended to the target feature category settings and attributes duplicated based on category settings of source vector features. Existing layer/category pairs are not removed from category settings of the target features.</li> <li><i>Feature type conversion</i> <br/> Change feature type of selected geometry features. Points are converted to centroids, centroids to points, lines to boundaries and boundaries to lines.</li> <li><i>Flip selected lines/boundaries</i> <br/> Flip direction of selected linear features (lines or boundaries).</li> <li><i>Merge selected lines/boundaries</i> <br/> Merge (at least two) selected vector lines or boundaries. The geometry of the merged vector lines can be changed. If the second line from two selected lines is in opposite direction to the first, it will be flipped. See also module <i>v.build.polylines</i>.</li> <li><i>Snap selected lines/boundaries (only to nodes)</i> <br/> Snap vector features in given threshold. See also module <i>v.clean</i>. Note that this tool supports only snapping to nodes. Snapping to vector features from background vector map is not currently supported.</li> <li><i>Split line/boundary</i> <br/> Split selected line or boundary on given position.</li> <li><i>Query tool</i> <br/> Select vector features by defining a threshold for min/max length value (linear features or dangles).</li> <li><i>Z-bulk labeling of 3D lines</i> <br/> Assign z coordinate values to 3D vector lines in bounding box. This is useful for labeling contour lines.</li>
</ul> <dl> 
<dt>  <i>Undo</i></dt> 
<dd>Undo previous operations (Ctrl+Z).</dd> 
<dt>  <i>Redo</i></dt> 
<dd>Redo previous operations (Ctrl+Y).</dd> 
<dt>  <i>Settings</i></dt> 
<dd>Digitizer settings (Ctrl+T).</dd> 
<dt>  <i>Show help</i></dt> 
<dd>Show help page for the Digitizer (Ctrl+H).</dd> 
<dt>  <i>Quit digitizing tool</i></dt> 
<dd>Changes in vector map can be optionally discarded when digitizing session is quited (Ctrl+Q).</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt><b>Mouse button functions:</b></dt> 
<dd></dd> 
<dt><i>Left</i> - select or deselect features</dt> 
 
<dt><i>Control+Left</i> - cancel action or undo vertex when digitizing lines</dt> 
 
<dt><i>Right</i> - confirm action</dt> 

</dl>
<p><i>Dead (deleted)</i> features are only marked as ’dead’ in the geometry file but remain there and occupy space. Any vector module used afterwards on this vector map which really reads and writes vector geometry (so not <i>g.copy</i>) will write only features which are ’alive’.</p>
<p><i>Added or modified</i> vector features are <i>snapped</i> to existing vector features (Settings→General→Snapping). To disable snapping set the snapping threshold to ’0’.</p>
<p>If the digitizer crashes for some reason, the changes are automatically saved. Broken topology can be repaired by running <i>v.build</i>.</p>
<p>GRASS uses a topological vector format, meaning that a common boundary of two polygons is only stored once. When digitizing polygons it is thus important to be able to only draw each boundary once. When drawing a polygon adjacent to an existing polygon, one has to first split the existing boundary at the points where the new boundary will be attached. Snapping should be set to ensure that the new boundaries are automatically attached to the chosen points.</p> <h2>REFERENCES</h2> <ul> <li>GRASS Vedit Library</li> <li>Vector Database Management (Wiki page)</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p><i></i> <i>v.edit,</i> <i>v.category,</i> <i>v.build,</i> <i>g.gui.rdigit,</i> <i>wxGUI.rdigit</i> <i></i></p>
<p>See also the WxGUI Vector Digitizer Wiki page including video tutorials.</p> <h2>AUTHOR</h2>
<p>Martin Landa, FBK-irst (2007-2008), Trento, Italy, and Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Vector Digitizer source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
