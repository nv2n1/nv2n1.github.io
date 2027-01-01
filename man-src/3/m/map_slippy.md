---
title: "map_slippy(3)"
name: "map_slippy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map_slippy/"
description: "map::slippy – Common code for slippy based map packages"
---

<p>map::slippy – Common code for slippy based map packages</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require map::slippy ?0.10?</p><p>::map slippy geo box 2point zoom geobox</p><p>::map slippy geo box center geobox</p><p>::map slippy geo box corners geobox</p><p>::map slippy geo box diameter geobox</p><p>::map slippy geo box dimensions geobox</p><p>::map slippy geo box fit geobox canvdim zmax ?zmin?</p><p>::map slippy geo box inside geobox geo</p><p>::map slippy geo box limit geobox</p><p>::map slippy geo box opposites geobox</p><p>::map slippy geo box perimeter geobox</p><p>::map slippy geo box valid geobox</p><p>::map slippy geo box valid-list geoboxes</p><p>::map slippy geo distance geo1 geo2</p><p>::map slippy geo distance* closed geo...</p><p>::map slippy geo distance-list closed geo-list</p><p>::map slippy geo limit geo</p><p>::map slippy geo bbox geo...</p><p>::map slippy geo bbox-list geo-list</p><p>::map slippy geo center geo...</p><p>::map slippy geo center-list geo-list</p><p>::map slippy geo diameter geo...</p><p>::map slippy geo diameter-list geo-list</p><p>::map slippy geo 2point zoom geo</p><p>::map slippy geo 2point* zoom geo...</p><p>::map slippy geo 2point-list zoom geo-list</p><p>::map slippy geo valid geo</p><p>::map slippy geo valid-list geos</p><p>::map slippy length level</p><p>::map slippy limit2 x</p><p>::map slippy limit3 x</p><p>::map slippy limit6 x</p><p>::map slippy point box 2geo zoom pointbox</p><p>::map slippy point box center pointbox</p><p>::map slippy point box corners pointbox</p><p>::map slippy point box diameter pointbox</p><p>::map slippy point box dimensions pointbox</p><p>::map slippy point box inside pointbox point</p><p>::map slippy point box opposites pointbox</p><p>::map slippy point box perimeter pointbox</p><p>::map slippy point distance point1 point2</p><p>::map slippy point distance* closed point...</p><p>::map slippy point distance-list closed point-list</p><p>::map slippy point bbox point...</p><p>::map slippy point bbox-list point-list</p><p>::map slippy point center point...</p><p>::map slippy point center-list point-list</p><p>::map slippy point diameter point...</p><p>::map slippy point diameter-list point-list</p><p>::map slippy point 2geo zoom point</p><p>::map slippy point 2geo* zoom point...</p><p>::map slippy point 2geo-list zoom point-list</p><p>::map slippy point simplify radial threshold point-list</p><p>::map slippy point simplify rdp point-list</p><p>::map slippy pretty-distance x</p><p>::map slippy tiles level</p><p>::map slippy tile size</p><p>::map slippy tile valid zoom row column levels ?msgvar?</p><p>::map slippy valid latitude x</p><p>::map slippy valid longitude x</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a number of methods doing things needed by all types of slippy-based map packages.</p>
<p><i>BEWARE</i>, <i>Attention</i> Version <i>0.9</i> is <i>NOT backward compatible</i> with version 0.7 and earlier. The entire API was <i>heavily revised and changed</i>.</p>
<p><i>Note:</i> For the representation of locations in the various coordinate systems used by the commands of this package please read section <b>Coordinate systems</b>. The command descriptions will not repeat them, and assume that they are understood already.</p> <h2>COORDINATE SYSTEMS</h2>
<p>The commands of this package operate in two distinct coordinate systems, geographical locations, and points. The former represents coordinates for locations on Earth, while the latter is for use on Tk <i>canvas</i> widgets.</p> <h3>GEOGRAPHIC</h3>
<p>Geographical locations (short: <i>geo</i>) are represented by a pair of <i>Latitude</i> and <i>Longitude</i> values, each of which is measured in degrees, as they are essentially angles.</p>
<p>The <b>Zero</b> longitude is the <i>Greenwich meridian</i>, with positive values going <i>east</i>, and negative values going <i>west</i>, for a total range of +/- 180 degrees. Note that +180 and -180 longitude are the same <i>meridian</i>, opposite to Greenwich.</p>
<p>The <b>zero</b> latitude is the <i>Equator</i>, with positive values going <i>north</i> and negative values going <i>south</i>. While the true range is +/- 90 degrees the projection used by the package requires us to cap the range at roughly +/- <b>85.05112877983284</b> degrees. This means that the North and South poles are not representable and not part of any map.</p>
<p>A geographical location is represented by a list containing two values, the latitude, and longitude of the location, in this order.</p>
<p>A geographical bounding box is represented by a list containing four values, the minimal latitude and longitude of the box, and the maximal latitude and longitude of the box, in this order.</p>
<p>Geographical locations and boxes can be converted to points and their boxes by means of an additional parameter, the <i>zoom</i> level. This parameter indicates the size of the map in the canvas the coordinates are to be projected into.</p> <h3>POINTS</h3>
<p>Points (short: <i>point</i>) are represented by a pair of <i>x</i> and <i>y</i> values, each of which is measured in pixels. They reference a location in a Tk <i>canvas</i> widget. As a map can be shown at different degrees of magnification, the exact pixel coordinates for a geographical location depend on this <i>zoom</i> level.</p>
<p>For the following explanation to make sense it should be noted that a map shown in a Tk <i>canvas</i> widget is split into equal-sized quadratic <i>tiles</i>.</p>
<p>Point coordinates are tile coordinates scaled by the size of these tiles. This package uses tiles of size <b>256</b>, which is the standard size used by many online servers providing map tiles of some kind or other.</p>
<p>A point is represented by a list containing the x- and y-coordinates of the lcoation, in this in this order.</p>
<p>A point bounding box is represented by a list containing four values, the minimal x and y of the box, and the maximal x and y of the box, in this order.</p>
<p>Point locations and boxes can be converted to geographical locations and their boxes by means of an additional parameter, the <i>zoom</i> level. This parameter indicates the size of the map in the canvas the coordinates are projected from.</p>
<p>Tile coordinates appear only in one place of the API, in the signature of command <b>map slippy tile valid</b>. Everything else uses Point coordinates.</p>
<p>Using tile coordinates in the following however makes the structure of the map at the various <i>zoom</i> levels (maginification factors) easier to explain.</p>
<p>Generally the integer part of the tile coordinates represent the row and column number of a tile of the map, wheras the fractional parts signal how far inside that tile the location in question is, with pure integer coordinates (no fractional part) representing the upper left corner of a tile.</p>
<p>The zero point of the map is at the upper left corner, regardless of zoom level, with larger coordinates going right (east) and down (south), and smaller coordinates going left (west) and up (north). Again regardless of zoom level.</p>
<p>Negative coordinates are not allowed.</p>
<p>At zoom level <b>0</b> the entire map is represented by a single tile, putting the geographic zero at 1/2, 1/2 in terms of tile coordinates, and the range of tile coordinates as [0...1].</p>
<p>When going from zoom level <b>N</b> to the next deeper (magnified) level (<b>N</b>+1) each tile of level <b>N</b> is split into its four quadrants, which then are the tiles of level <b>N</b>+1.</p>
<p>This means that at zoom level <b>N</b> the map is sliced (horizontally and vertically) into <b>2^N</b> rows and columns, for a total of <b>4^N</b> tiles, with the tile coordinates ranging from <b>0</b> to <b>2^N+1</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::map</b> <b>slippy geo box 2point</b> <i>zoom</i> <i>geobox</i></dt> 
<dd>The command converts the geographical box <i>geobox</i> to a point box in the canvas, for the specified <i>zoom</i> level, and returns that box.</dd> 
<dt><b>::map</b> <b>slippy geo box center</b> <i>geobox</i></dt> 
<dd>The command returns the center of the geographical box <i>geobox</i>.</dd> 
<dt><b>::map</b> <b>slippy geo box corners</b> <i>geobox</i></dt> 
<dd>This command returns a list containing the four corner locations implied by the geographical box <i>geobox</i>. The four points are top-left, bottom-left, top-right, and bottom-right, in that order.</dd> 
<dt><b>::map</b> <b>slippy geo box diameter</b> <i>geobox</i></dt> 
<dd>The command returns the diameter of the geographical box <i>geobox</i>, in meters.</dd> 
<dt><b>::map</b> <b>slippy geo box dimensions</b> <i>geobox</i></dt> 
<dd>The command returns the dimensions of the geographical box <i>geobox</i>, width and height, in this order.</dd> 
<dt><b>::map</b> <b>slippy geo box fit</b> <i>geobox</i> <i>canvdim</i> <i>zmax</i> ?<i>zmin</i>?</dt> 
<dd>This command calculates the zoom level such that the <i>geobox</i> will fit into a viewport given by <i>canvdim</i> (a 2-element list containing the width and height of said viewport) and returns it. <p>The zoom level will be made to fit within the range <i>zmin</i>...<i>zmax</i>. When <i>zmin</i> is not specified it will default to <b>0</b>.</p> </dd> 
<dt><b>::map</b> <b>slippy geo box inside</b> <i>geobox</i> <i>geo</i></dt> 
<dd>The command tests if the geographical location <i>geo</i> is contained in the geographical box <i>geobox</i> or not. It returns <b>true</b> if so, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy geo box limit</b> <i>geobox</i></dt> 
<dd>This command limits the geographical box to at most 6 decimals and returns the result. <p>For geographical coordinates 6 decimals is roughly equivalent to a grid of 11.1 cm.</p> </dd> 
<dt><b>::map</b> <b>slippy geo box opposites</b> <i>geobox</i></dt> 
<dd>This command returns a list containing the two principal corner locations implied by the geographical box <i>geobox</i>. The two points are top-left, and bottom-right, in that order.</dd> 
<dt><b>::map</b> <b>slippy geo box perimeter</b> <i>geobox</i></dt> 
<dd>The command returns the perimeter of the geographical box <i>geobox</i>, in meters.</dd> 
<dt><b>::map</b> <b>slippy geo box valid</b> <i>geobox</i></dt> 
<dd>This commands tests if the specified geographical box contains only valid latitudes and longitudes. It returns <b>true</b> if the box is valid, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy geo box valid-list</b> <i>geoboxes</i></dt> 
<dd>This commands tests if the list of geographical boxes contains only valid latitudes and longitudes. It returns <b>true</b> if all the boxes are valid, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy geo distance</b> <i>geo1</i> <i>geo2</i></dt> 
<dd>This command computes the great-circle distance between the two geographical locations in meters and returns that value. <p>The code is based on <i>https://wiki.tcl-lang.org/page/geodesy</i> take on the <i>haversine formula</i> [https://en.wikipedia.org/wiki/Haversine_formula].</p> </dd> 
<dt><b>::map</b> <b>slippy geo distance*</b> <i>closed</i> <i>geo</i>...</dt> 
<dd>An extension of <b>map slippy geo distance</b> this command computes the cumulative distance along the path specified by the ordered set of geographical locations in meters, and returns it. <p>If the path is marked as <i>closed</i> (i.e. a polygon/loop) the result contains the distance between last and first element of the path as well, making the result the length of the perimeter of the area described by the locations.</p> </dd> 
<dt><b>::map</b> <b>slippy geo distance-list</b> <i>closed</i> <i>geo-list</i></dt> 
<dd>As a variant of <b>map slippy geo distance*</b> this command takes the path to compute the length of as a single list of geographical locations, instead of a varying number of arguments.</dd> 
<dt><b>::map</b> <b>slippy geo limit</b> <i>geo</i></dt> 
<dd>This command limits the geographical location to at most 6 decimals and returns the result. <p>For geographical coordinates 6 decimals is roughly equivalent to a grid of 11.1 cm.</p> </dd> 
<dt><b>::map</b> <b>slippy geo bbox</b> <i>geo</i>...</dt> 
 
<dt><b>::map</b> <b>slippy geo bbox-list</b> <i>geo-list</i></dt> 
<dd>These two commands compute the bounding box for the specified set of geographical locations and return a geographical box. <p>When no geographical locations are specified the box is &quot;<b>0 0 0 0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy geo center</b> <i>geo</i>...</dt> 
 
<dt><b>::map</b> <b>slippy geo center-list</b> <i>geo-list</i></dt> 
<dd>These two commands compute the center of the bounding box for the specified set of geographical locations. <p>When no geographical locations are specified the center is &quot;<b>0 0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy geo diameter</b> <i>geo</i>...</dt> 
 
<dt><b>::map</b> <b>slippy geo diameter-list</b> <i>geo-list</i></dt> 
<dd>These two commands compute the diameter for the specified set of geographical locations, in meters. The diameter is the maximum of the pair-wise distances between all locations. <p>When less than two geographical locations are specified the diameter is &quot;<b>0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy geo 2point</b> <i>zoom</i> <i>geo</i></dt> 
<dd>This command converts the geographical location <i>geo</i> to a point in the canvas, for the specified <i>zoom</i> level, and returns that point.</dd> 
<dt><b>::map</b> <b>slippy geo 2point*</b> <i>zoom</i> <i>geo</i>...</dt> 
 
<dt><b>::map</b> <b>slippy geo 2point-list</b> <i>zoom</i> <i>geo-list</i></dt> 
<dd>These two commands are extensions of <b>map slippy geo 2point</b> which take a series of geographical locations as either a varying number of arguments or a single list, convert them all to points as per the specified <i>zoom</i> level and return a list of the results.</dd> 
<dt><b>::map</b> <b>slippy geo valid</b> <i>geo</i></dt> 
<dd>This commands tests if the specified geographical location contains only valid latitudes and longitudes. It returns <b>true</b> if the location is valid, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy geo valid-list</b> <i>geos</i></dt> 
<dd>This commands tests if the list of geographical locations contains only valid latitudes and longitudes. It returns <b>true</b> if all the locations are valid, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy length</b> <i>level</i></dt> 
<dd>This command returns the width/height of a slippy-based map at the specified zoom <i>level</i>, in pixels. This is, in essence, the result of</dd>
</dl> <pre>expr { [tiles $level] * [tile size] }
</pre> <dl> 
<dt><b>::map</b> <b>slippy limit2</b> <i>x</i></dt> 
 
<dt><b>::map</b> <b>slippy limit3</b> <i>x</i></dt> 
 
<dt><b>::map</b> <b>slippy limit6</b> <i>x</i></dt> 
<dd>This command limits the value to at most 2, 3, or 6 decimals and returns the result. <p>For geographical coordinates 6 decimals is roughly equivalent to a grid of 11.1 cm.</p> </dd> 
<dt><b>::map</b> <b>slippy point box 2geo</b> <i>zoom</i> <i>pointbox</i></dt> 
<dd>The command converts the point box <i>pointbox</i> to a geographical box in the canvas, as per the specified <i>zoom</i> level, and returns that box.</dd> 
<dt><b>::map</b> <b>slippy point box center</b> <i>pointbox</i></dt> 
<dd>The command returns the center of the <i>pointbox</i>.</dd> 
<dt><b>::map</b> <b>slippy point box corners</b> <i>pointbox</i></dt> 
<dd>This command returns a list containing the four corner locations implied by the point box <i>pointbox</i>. The four points are top-left, bottom-left, top-right, and bottom-right, in that order.</dd> 
<dt><b>::map</b> <b>slippy point box diameter</b> <i>pointbox</i></dt> 
<dd>The command returns the diameter of the <i>pointbox</i>, in pixels.</dd> 
<dt><b>::map</b> <b>slippy point box dimensions</b> <i>pointbox</i></dt> 
<dd>The command returns the dimensions of the <i>pointbox</i>, width and height, in this order.</dd> 
<dt><b>::map</b> <b>slippy point box inside</b> <i>pointbox</i> <i>point</i></dt> 
<dd>The command tests if the <i>point</i> is contained in the <i>pointbox</i> or not. It returns <b>true</b> if so, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy point box opposites</b> <i>pointbox</i></dt> 
<dd>This command returns a list containing the two principal corner locations implied by the point box <i>pointbox</i>. The two points are top-left, and bottom-right, in that order.</dd> 
<dt><b>::map</b> <b>slippy point box perimeter</b> <i>pointbox</i></dt> 
<dd>The command returns the perimeter of the <i>pointbox</i>, in pixels.</dd> 
<dt><b>::map</b> <b>slippy point distance</b> <i>point1</i> <i>point2</i></dt> 
<dd>This command computes the euclidena distance between the two points in pixels and returns that value.</dd> 
<dt><b>::map</b> <b>slippy point distance*</b> <i>closed</i> <i>point</i>...</dt> 
<dd>An extension of <b>map slippy point distance</b> this command computes the cumulative distance along the path specified by the ordered set of points, and returns it. <p>If the path is marked as <i>closed</i> (i.e. a polygon/loop) the result contains the distance between last and first element of the path as well, making the result the length of the perimeter of the area described by the locations.</p> </dd> 
<dt><b>::map</b> <b>slippy point distance-list</b> <i>closed</i> <i>point-list</i></dt> 
<dd>As a variant of <b>map slippy point distance*</b> this command takes the path to compute the length of as a single list of points, instead of a varying number of arguments.</dd> 
<dt><b>::map</b> <b>slippy point bbox</b> <i>point</i>...</dt> 
 
<dt><b>::map</b> <b>slippy point bbox-list</b> <i>point-list</i></dt> 
<dd>These two commands compute the bounding box for the specified set of points and return a point box. <p>When no points are specified the box is &quot;<b>0 0 0 0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy point center</b> <i>point</i>...</dt> 
 
<dt><b>::map</b> <b>slippy point center-list</b> <i>point-list</i></dt> 
<dd>These two commands compute the center of the bounding box for the specified set of points. <p>When no points are specified the center is &quot;<b>0 0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy point diameter</b> <i>point</i>...</dt> 
 
<dt><b>::map</b> <b>slippy point diameter-list</b> <i>point-list</i></dt> 
<dd>These two commands compute the diameter for the specified set of points, in pixels. The diameter is the maximum of the pair-wise distances between all locations. <p>When less than two points are specified the diameter is &quot;<b>0</b>&quot;.</p> <p>The locations are specified as either a varying number of arguments, or as a single list.</p> </dd> 
<dt><b>::map</b> <b>slippy point 2geo</b> <i>zoom</i> <i>point</i></dt> 
<dd>This command converts the <i>point</i> in the canvas, for the specified <i>zoom</i> level, to a geograhical location, and returns that location.</dd> 
<dt><b>::map</b> <b>slippy point 2geo*</b> <i>zoom</i> <i>point</i>...</dt> 
 
<dt><b>::map</b> <b>slippy point 2geo-list</b> <i>zoom</i> <i>point-list</i></dt> 
<dd>These two commands are extensions of <b>map slippy point 2geo</b> which take a series of points as either a varying number of arguments or a single list, convert them all to geographical locations as per the specified <i>zoom</i> level and return a list of the results.</dd> 
<dt><b>::map</b> <b>slippy point simplify radial</b> <i>threshold</i> <i>point-list</i></dt> 
<dd>This command takes a path of points (as a single list), simplifies the path using the <i>Radial Distance</i> algorithm and returns the simplified path as list of points. <p>In essence the algorithm keeps only the first of adjacent points nearer to that first point than the threshold, and drops the others.</p> </dd> 
<dt><b>::map</b> <b>slippy point simplify rdp</b> <i>point-list</i></dt> 
<dd>This command takes a patch of points (as a single list), simplifies it using the <i>non-parametric</i> <i>Ramer-Douglas-Peucker</i> algorithm and returns the simplified path as list of points.</dd> 
<dt><b>::map</b> <b>slippy pretty-distance</b> <i>x</i></dt> 
<dd>This methods formats the distance <i>x</i> (in meters) for display and returns the resulting string (including the chosen unit). <p>Sub-kilometer distances are limited to 2 decimals, i.e. centimeters, whereas Kilometers are limited to 3 decimals, i.e. meters.</p> </dd> 
<dt><b>::map</b> <b>slippy tiles</b> <i>level</i></dt> 
<dd>This command returns the width/height of a slippy-based map at the specified zoom <i>level</i>, in <i>tiles</i>.</dd> 
<dt><b>::map</b> <b>slippy tile size</b></dt> 
<dd>This command returns the width/height of a tile in a slippy-based map, in pixels.</dd> 
<dt><b>::map</b> <b>slippy tile valid</b> <i>zoom</i> <i>row</i> <i>column</i> <i>levels</i> ?<i>msgvar</i>?</dt> 
<dd>This command checks if the tile described by <i>zoom</i>, <i>row</i>, and <i>column</i> is valid for a slippy-based map having that many zoom <i>levels</i>, or not. The result is a boolean value, <b>true</b> if the tile is valid, and <b>false</b> otherwise. In the latter case a message is left in the variable named by <i>msgvar</i>, should it be specified.</dd> 
<dt><b>::map</b> <b>slippy valid latitude</b> <i>x</i></dt> 
<dd>This commands tests if the argument <i>x</i> is a valid latitude value, and returns the boolean result of that test. I.e. <b>true</b> if the value is valid, and <b>false</b> else.</dd> 
<dt><b>::map</b> <b>slippy valid longitude</b> <i>x</i></dt> 
<dd>This commands tests if the argument <i>x</i> is a valid longitude value, and returns the boolean result of that test. I.e. <b>true</b> if the value is valid, and <b>false</b> else.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://wiki.openstreetmap.org/wiki/Main_Page</i></dd>
</dl> <h2>KEYWORDS</h2>
<p>geodesy, geography, latitute, location, longitude, map, slippy, zoom</p>
