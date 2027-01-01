---
title: "v.edit(1)"
name: "v-edit"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-edit/"
description: "v.edit – Edits a vector map, allows adding, deleting and modifying selected vector features."
---

<p><i></i><b>v.edit</b> - Edits a vector map, allows adding, deleting and modifying selected vector features.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, editing, line, node, point, vertex, level1</p> <h2>SYNOPSIS</h2>
<p>v.edit v.edit --help v.edit [-rcnb1p] map=name [layer=string] [type=string[,string,...]] tool=string [input=name] [move=x,y,z] [threshold=float[,float,...]] [ids=range] [cats=range] [coords=x,y[,x,y,...]] [bbox=x1,y1,x2,y2] [polygon=x,y[,x,y,...]] [where=sql_query] [query=string] [bgmap=name[,name,...]] [snap=string] [zbulk=value,step] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Reverse selection</dd> 
<dt><b>-c</b></dt> 
<dd>Close added boundaries (using threshold distance)</dd> 
<dt><b>-n</b></dt> 
<dd>Do not expect header of input data</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
<dt><b>-1</b></dt> 
<dd>Modify only first found feature in bounding box</dd> 
<dt><b>-p</b></dt> 
<dd>Connect parallel lines (using extend tools and threshold distance)</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map to edit <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>tool</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Tool <br/> Options: <i>create, add, delete, copy, move, flip, catadd, catdel, merge, break, snap, connect, extend, extendstart, extendend, chtype, vertexadd, vertexdel, vertexmove, areadel, zbulk, select</i> <br/> <b>create</b>: Create new (empty) vector map <br/> <b>add</b>: Add new features to existing vector map <br/> <b>delete</b>: Delete selected features from vector map <br/> <b>copy</b>: Copy selected features <br/> <b>move</b>: Move selected features in vector map <br/> <b>flip</b>: Flip direction of selected vector lines <br/> <b>catadd</b>: Set new categories to selected vector features for defined layer <br/> <b>catdel</b>: Delete categories from selected vector features for defined layer <br/> <b>merge</b>: Merge selected vector lines <br/> <b>break</b>: Break/split vector lines <br/> <b>snap</b>: Snap vector features in given threshold <br/> <b>connect</b>: Connect two lines <br/> <b>extend</b>: Extend lines <br/> <b>extendstart</b>: Extend start nodes <br/> <b>extendend</b>: Extend end nodes <br/> <b>chtype</b>: Change feature type (point&lt;-&gt;centroid, line&lt;-&gt;boundary) <br/> <b>vertexadd</b>: Add new vertex to selected vector lines <br/> <b>vertexdel</b>: Remove vertex from selected vector lines <br/> <b>vertexmove</b>: Move vertex of selected vector lines <br/> <b>areadel</b>: Delete selected areas from vector map (based on selected centroids) <br/> <b>zbulk</b>: Z bulk-labeling (automated assignment of z coordinate to vector lines) <br/> <b>select</b>: Select lines and print their ID’s</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of file containing data in GRASS ASCII vector format <br/> ’-’ for standard input</dd> 
<dt><b>move</b>=<i>x,y,z</i></dt> 
<dd>Difference in x,y,z direction for moving feature or vertex</dd> 
<dt><b>threshold</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Threshold distance (coords,snap,query) <br/> ’-1’ for threshold based on the current resolution settings <br/> Default: <i>-1,0,0</i></dd> 
<dt><b>ids</b>=<i>range</i></dt> 
<dd>Feature ids <br/> Example: 1,3,7-9,13</dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>coords</b>=<i>x,y[,</i><i>x,y</i>,...]</dt> 
<dd>List of point coordinates</dd> 
<dt><b>bbox</b>=<i>x1,y1,x2,y2</i></dt> 
<dd>Bounding box for selecting features</dd> 
<dt><b>polygon</b>=<i>x,y[,</i><i>x,y</i>,...]</dt> 
<dd>Polygon for selecting features</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>query</b>=<i>string</i></dt> 
<dd>Query tool <br/> For ’shorter’ use negative threshold value, positive value for ’longer’ <br/> Options: <i>length, dangle</i> <br/> <b>length</b>: Select only lines or boundaries shorter/longer than threshold distance <br/> <b>dangle</b>: Select dangles shorter/longer than threshold distance</dd> 
<dt><b>bgmap</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of background vector map(s)</dd> 
<dt><b>snap</b>=<i>string</i></dt> 
<dd>Snap added or modified features in the given threshold to the nearest existing feature <br/> Options: <i>no, node, vertex</i> <br/> Default: <i>no</i> <br/> <b>no</b>: Not apply snapping <br/> <b>node</b>: Snap only to node <br/> <b>vertex</b>: Allow snapping also to vertex</dd> 
<dt><b>zbulk</b>=<i>value,step</i></dt> 
<dd>Starting value and step for z bulk-labeling <br/> Pair: value,step (e.g. 1100,10)</dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>v.edit</i> allows the user to edit a vector map via command line interface.</p>
<p><i>v.edit</i> supports only &quot;simple&quot; vector features: points, centroids, lines and boundaries. Currently, only 2D vector features (except of <b>tool=zbulk</b>) are supported.</p>
<p>Provides editing features’ geometry. Attribute data connected to the vector map are not modified at all.</p>
<p>Vector features can be selected either by internal <b>id</b>, category number <b>cats</b>, coordinates <b>coords</b>, bounding box <b>bbox</b>, <b>polygon</b>, <b>where</b> statement (attribute data) or by <b>query</b>. Selecting features by coordinates is affected by the current 2D resolution or by the threshold distance given by <b>threshold</b>. The options are <i>orthogonal</i>, i.e. can be used in various combinations. For example: <br/>
</p>
<pre>v.edit map=roads tool=select \
  coord=599505,4921010,603389.0625,4918292.1875 \
  threshold=10000 where=&quot;label=’interstate’&quot;
</pre><p>selects all features (and prints their id’s to standard output) covered by two bounding boxes (center at 599505,4921010 and 603389.0625,4918292.1875, size 2*10000) with attribute label=’interstate’.</p><h2>NOTES</h2>
<p>If no vector features are selected or the flag <b>-b</b> is used, topology is not build at the end.</p> <h2>USAGE</h2> <h3>Feature selection</h3>
<p>Vector features can be selected in several ways:</p> <ul> <li><b>ids</b> - using internal (unique) feature id’s</li> <li><b>cats</b> - using category numbers</li> <li><b>coords</b> - using x,y coordinate pairs (center of bounding box, size defined by <b>threshold</b>)</li> <li><b>bbox</b> - using bounding box</li> <li><b>polygon</b> - using polygon (at least 3 coordinate pairs have to be set)</li> <li><b>where</b> - using where statement (attribute data)</li> <li><b>query</b> - special query (e.g. minimal vector line length)</li>
</ul><p>Additional parameters for vector feature specification are:</p><ul> <li><b>layer</b> - layer number (currently used only with <b>cats</b> or <b>where</b> option)</li> <li><b>threshold</b> - threshold distance used for selecting vector features by coordinates</li>
</ul> <h3>Tool description</h3> <ul> <li><b>create</b> - Create new (empty) vector map (see also <i>v.in.ascii</i>). Optionally vector features (in GRASS ASCII vector format) can be read from standard input (<b>input=-</b>) or from the text file given by the <b>input</b> option.</li> <li><b>add</b> - Add new vector features (defined in GRASS ASCII vector format) to existing vector map. Features can be read from standard input or from the given text file (<b>input</b> option). If no header is given, the <b>-n</b> flag must be used. Added features can be snapped (defined by <b>snap</b> parameter) to nodes or vertices based on threshold distance <b>threshold</b>.</li> <li><b>delete</b> - Delete selected vector features from existing vector map.</li> <li><b>copy</b> - Make identical copy of selected vector features. If background map <b>bgmap</b> is given copy features from background map, not from currently modified vector map.</li> <li><b>move</b> - Move selected features of existing vector map relatively to their current location. This tool requires <b>move</b> option. The option defines coordinates of the movement direction. Moved features can be snapped (defined by <b>snap</b> parameter) to nodes or vertices based on threshold distance <b>threshold</b>.</li> <li><b>flip</b> - Flip direction of selected vector lines (lines or boundaries).</li> <li><b>catadd</b> - Add new layer category(ies) to selected vector feature(s). Category can be later used for new database entry.</li> <li><b>catdel</b> - Delete layer category(ies) of selected vector feature(s).</li> <li><b>merge</b> - Merge (at least two) selected vector lines or boundaries. The geometry of the merged vector lines can be changed. If the second line from two selected lines is in opposite direction to the first, it will be flipped. See also module <i>v.build.polylines</i>.</li> <li><b>break</b> - Split given vector line or boundary into two lines on location given by <b>coords</b>. If <b>coords</b> not given, breaks all selected lines at each intersection (based on <i>v.clean</i>, tool=break).</li> <li><b>snap</b> - Snap vector features in given threshold. See also module <i>v.clean</i>. Note that this tool supports only snapping to nodes. Parameters <b>snap</b> and <b>bgmap</b> are ignored.</li> <li><b>connect</b> - Connect selected lines or boundaries, the first given line is connected to the second one. The second line is broken if necessary. The lines are connected only if distance between them is not greater than snapping threshold distance <b>threshold</b>.</li> <li><b>extend</b> - Extend selected lines or boundaries without changing the current shape. Similar to <b>connect</b>, but the first and second lines are both extended until they intersect. The second line is broken if necessary. The lines are extended only if distance between them is not greater than snapping threshold distance <b>threshold</b>. If the first and second lines are parallel and do not intersect, no lines are extended. Use the <b>-p</b> flag to extend the first line across the parallel gap.</li> <li><b>extendstart</b> - Similar to <b>extend</b>, but extend at start nodes only. Start nodes are used to select the second line and the end node of that line can also be extended if it is within the snapping threshold distance given by <b>threshold</b>.</li> <li><b>extendend</b> - Similar to <b>extend</b>, but extend at end nodes only.</li> <li><b>chtype</b> - Change feature type of selected geometry objects. Points are converted to centroids, centroids to points, lines to boundaries and boundaries to lines.</li> <li><b>vertexadd</b> - Add vertex(ces) to the given vector lines or boundaries. Location of the new vertex is given by <b>coord</b> option. If -1 is given only first found line or boundary in bounding box is modified.</li> <li><b>vertexdel</b> - Remove vertex(ces) specified by <b>coords</b> option. If -1 is given only first found line or boundary in bounding box is modified.</li> <li><b>vertexmove</b> - Move vertex(ces) specified by <b>coords</b> option. Direction of the movement is specified by the <b>move</b> option. If -1 is given only first found line or boundary in bounding box is modified. Moved vertex can be snapped (defined <b>snap</b>) to nodes or vertices based on threshold distance <b>threshold</b>.</li> <li><b>zbulk</b> - Assign z coordinate to 3D vector lines in given bounding box. The first found line will get z coordinate based on value given by <b>zbulk</b> parameter. Z coordinate of other selected lines will be increased by step given by <b>zbulk</b> parameter. This tool strictly requires <b>bbox</b> and <b>zbulk</b> parameter. Also input vector map must be 3D.</li> <li><b>select</b> - Print comma separated list of selected line id’s. No editing is done.</li>
</ul> <h2>EXAMPLES</h2> <h3>Create new vector map</h3>
<p>Create new (empty) vector map: <br/>
</p>
<pre>v.edit tool=create map=vectmap
</pre>
<p>Create new vector map and read data from file ’roads.txt’: <br/>
</p>
<pre>v.out.ascii in=roads format=standard &gt; roads.txt;
v.edit tool=create map=vectmap input=roads.txt
</pre>
<p>or alternatively <br/>
</p>
<pre>cat roads.txt | v.edit tool=create map=vectmap input=-
</pre> <h3>Add new features to existing vector map</h3>
<p>Add a new point to the vector map (without header): <br/>
</p>
<pre>echo &quot;P 1 1
 640794 214874
 1 1&quot; | v.edit -n tool=add map=vectmap input=-
# insert new row for each category in attribute table if doesn’t exist yet
v.to.db map=vectmap option=cat
</pre>
<p>The input must be in GRASS ASCII vector format.</p>
<p>Add new features read from standard input: <br/>
</p>
<pre>v.out.ascii in=railroads format=standard | v.edit tool=add map=vectmap input=-
</pre> <h3>Delete selected features from vector map layer</h3>
<p>Remove all vector features with category number 1 or 2: <br/>
</p>
<pre>v.edit tool=delete map=roads cats=1,2
</pre>
<p>Remove all vector features except of those with category number 1 or 2 (reverse selection): <br/>
</p>
<pre>v.edit -r tool=delete map=roads cats=1,2
</pre>
<p>Remove features with category 1 or 2 located on coordinates 600952.625,4926107 (bounding box based on the current 2D resolution): <br/>
</p>
<pre>g.region -d;
v.edit tool=delete map=roads cats=1,2 coords=600952.625,4926107
</pre>
<p>Remove all features with category 1 and 2 covered by two bounding boxes (center coordinates 592542.892,4924766.996 and 603389.062,4918292.187, size 1000 map units): <br/>
</p>
<pre>v.edit map=roads tool=delete \
  coord=592542.892,4924766.996,603389.062,4918292.187 \
  threshold=1000 cat=1,2
</pre> <h3>Copy selected features from background map</h3>
<p>Copy all features with category number 1 from background map: <br/>
</p>
<pre>v.edit map=roads tool=copy bgmap=archsites cat=1
</pre> <h3>Move features</h3>
<p>Move feature (vector point) located on coordinates 602580,4918480 to coordinates 603580,4919480: <br/>
</p>
<pre>v.edit tool=move map=archsites coord=602580,4918480 th=1e-2 move=1000,1000
</pre>
<p>Move all features with category 1 1000 map units to the west and 1000 map units to the south. Moved features snap to nodes in threshold distance 10 map units: <br/>
</p>
<pre>v.edit tool=move map=roads cat=1 move=1000,-1000 snap=node threshold=-1,10
</pre>
<p>Move all features defined by bounding box 601530,4921560,602520,4922310 (W,S,E,N) 1000 map units to the east and 1000 map units to the north: <br/>
</p>
<pre>v.edit tool=move map=roads bbox=601530,4921560,602520,4922310 move=-1000,1000
</pre> <h3>Flip direction of vector lines</h3>
<p>Flip direction of all vector lines: <br/>
</p>
<pre>v.edit tool=flip map=streams cats=1-9999 type=line
</pre> <h3>Add / delete layer category number</h3>
<p>Add new layer/category 2/1, 2/3, 2/4, 2/5 to features covered by given polygon: <br/>
</p>
<pre>v.edit tool=catadd map=roads \
  polygon=599877.75,4925088.375,597164.812,4922524.5,601338.562,4920914.625 \
  layer=2 cat=1,3-5
</pre>
<p>Delete layer/category 1/1, line id 1: <br/>
</p>
<pre>v.edit tool=catdel map=roads id=1 cats=5
</pre> <h3>Merge lines</h3>
<p>Merge two lines with given category number: <br/>
</p>
<pre>v.edit map=roads tool=merge cat=4
</pre> <h3>Split line on given point</h3>
<p>Split line id 810 on coordinates 604268,4923570 in threshold 50 map units: <br/>
</p>
<pre>v.edit map=roads tool=break coords=604268,4923570 id=810 threshold=50
</pre> <h3>Break selected lines at each intersection</h3>
<p>Break selected lines (with category number 1) at each intersection: <br/>
</p>
<pre>v.edit map=roads tool=break cat=1
</pre> <h3>Snap lines</h3>
<p>Snap all lines using threshold distance 20 map units: <br/>
</p>
<pre>v.edit map=roads id=1-9999 tool=snap threshold=-1,20 type=line
</pre> <h3>Connect lines</h3>
<p>Connect line id 48 to line id 565: <br/>
</p>
<pre>v.edit map=roads tool=connect id=48,565
</pre>
<p>Connect line id 48 to line id 565; line id 60 to line id 50. Maximum threshold distance is 700 map units: <br/>
</p>
<pre>v.edit map=roads tool=connect id=48,565,60,50 threshold=-1,700
</pre> <h3>Add vertex</h3>
<p>Add new vertex to the line located at 600952,4926107, threshold is set to 1 map unit: <br/>
</p>
<pre>v.edit tool=vertexadd map=roads coords=600952,4926107 threshold=1
</pre> <h3>Delete vertices</h3>
<p>Delete vertex located at 593191.608,4925684.849 (threshold set to 0.1 map units). Modify only lines with category 1: <br/>
</p>
<pre>v.edit tool=vertexdel map=roads coord=593191.608,4925684.849 \
  threshold=1-e1 cats=1
</pre> <h3>Move vertices</h3>
<p>Move vertices located at 604441,4921088 (threshold set to 100 map units). Modify only lines with categories 1-10: <br/>
</p>
<pre>v.edit tool=vertexmove map=roads cats=1-10 coord=604441,4921088 \
  threshold=100 move=1000,1000
</pre> <h3>Select features and print their id’s</h3>
<p>Print id’s of selected features, e.g.: <br/>
</p>
<pre>v.edit map=soils@PERMANENT tool=select \
  bbox=595733.8125,4919781.75,598536.1875,4917396.75 --q
</pre>
<p>Example with <i>d.vect</i>: <br/>
</p>
<pre>d.erase;
d.vect roads;
d.vect -i map=roads cats=`v.edit map=roads tool=select \
  coord=592542.89243878,4924766.99622811,603389.0625,4918292.1875 \
  threshold=1000 --q` col=red
</pre>
<p>Select all lines shorter (or equal) than 10 map units: <br/>
</p>
<pre>v.edit map=roads tool=select query=length threshold=-1,0,-10
</pre>
<p>Select from given bounding box all lines longer then 200 map units: <br/>
</p>
<pre>v.edit map=roads tool=select bbox=598260,4919730,605100,4926240 query=length threshold=-1,0,200
</pre> <h3>Fix height of contours</h3>
<p>Input vector map contains 2D lines representing contours. Height can be assign to the contours using <b>tool=zbulk</b>. First of all 2D lines need to be converted to 3D lines: <br/>
</p>
<pre>v.extrude input=line2 output=line3 height=0 type=line
</pre>
<p>All lines which intersect with the line given by coordinates will be modified. First found line will get height 1000 map units, height of other selected lines will be increased by 10 map units. <br/>
</p>
<pre>v.edit a2 tool=zbulk bbox=586121.25049368,4911970.21547109,603092.60466035,4927071.25713776 \
   zbulk=1000,10
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.in.ascii,</i> <i>v.info,</i> <i>v.build,</i> <i>v.build.polylines,</i> <i>v.clean,</i> <i>v.extrude,</i> <i>v.split</i> <i></i></p>
<p>See also <i>wxGUI vector digitizer</i>.</p> <h2>AUTHORS</h2>
<p>Original author: Wolf Bergenheim - independent developer <br/> Initial updates: Jachym Cepicky, Mendel University of Agriculture and Forestry in Brno, Czech Republic <br/> Major update by Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy <br/> Extend tools by Huidae Cho</p> <h2>SOURCE CODE</h2>
<p>Available at: v.edit source code (history)</p>
<p>Latest change: Saturday Aug 23 21:41:42 2025 in commit: 5c461f9c6bdbb810700ee7615ad223f9abf46974</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
