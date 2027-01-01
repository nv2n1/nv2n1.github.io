---
title: "math_geometry(3)"
name: "math_geometry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math_geometry/"
description: "math::geometry – Geometrical computations"
---

<p>math::geometry – Geometrical computations</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require math::geometry ?1.4.2?</p><p>::math::geometry::+ point1 point2</p><p>::math::geometry::- point1 point2</p><p>::math::geometry::p x y</p><p>::math::geometry::distance point1 point2</p><p>::math::geometry::length point</p><p>::math::geometry::s* factor point</p><p>::math::geometry::direction angle</p><p>::math::geometry::h length</p><p>::math::geometry::v length</p><p>::math::geometry::between point1 point2 s</p><p>::math::geometry::octant point</p><p>::math::geometry::rect nw se</p><p>::math::geometry::nwse rect</p><p>::math::geometry::angle line</p><p>::math::geometry::angleBetween vector1 vector2</p><p>::math::geometry::inproduct vector1 vector2</p><p>::math::geometry::areaParallellogram vector1 vector2</p><p>::math::geometry::calculateDistanceToLine P line</p><p>::math::geometry::calculateDistanceToLineSegment P linesegment</p><p>::math::geometry::calculateDistanceToPolyline P polyline</p><p>::math::geometry::calculateDistanceToPolygon P polygon</p><p>::math::geometry::findClosestPointOnLine P line</p><p>::math::geometry::findClosestPointOnLineSegment P linesegment</p><p>::math::geometry::findClosestPointOnPolyline P polyline</p><p>::math::geometry::lengthOfPolyline polyline</p><p>::math::geometry::movePointInDirection P direction dist</p><p>::math::geometry::lineSegmentsIntersect linesegment1 linesegment2</p><p>::math::geometry::findLineSegmentIntersection linesegment1 linesegment2</p><p>::math::geometry::findLineIntersection line1 line2</p><p>::math::geometry::polylinesIntersect polyline1 polyline2</p><p>::math::geometry::polylinesBoundingIntersect polyline1 polyline2 granularity</p><p>::math::geometry::intervalsOverlap y1 y2 y3 y4 strict</p><p>::math::geometry::rectanglesOverlap P1 P2 Q1 Q2 strict</p><p>::math::geometry::bbox polyline</p><p>::math::geometry::overlapBBox polyline1 polyline2 ?strict?</p><p>::math::geometry::pointInsideBBox bbox point</p><p>::math::geometry::cathetusPoint pa pb cathetusLength ?location?</p><p>::math::geometry::parallel line offset ?orient?</p><p>::math::geometry::unitVector line</p><p>::math::geometry::pointInsidePolygon P polyline</p><p>::math::geometry::pointInsidePolygonAlt P polyline</p><p>::math::geometry::rectangleInsidePolygon P1 P2 polyline</p><p>::math::geometry::areaPolygon polygon</p><p>::math::geometry::translate vector polyline</p><p>::math::geometry::rotate angle polyline</p><p>::math::geometry::rotateAbout p angle polyline</p><p>::math::geometry::reflect angle polyline</p><p>::math::geometry::degToRad angle</p><p>::math::geometry::radToDeg angle</p><p>::math::geometry::circle centre radius</p><p>::math::geometry::circleTwoPoints point1 point2</p><p>::math::geometry::pointInsideCircle point circle</p><p>::math::geometry::lineIntersectsCircle line circle</p><p>::math::geometry::lineSegmentIntersectsCircle segment circle</p><p>::math::geometry::intersectionLineWithCircle line circle</p><p>::math::geometry::intersectionCircleWithCircle circle1 circle2</p><p>::math::geometry::tangentLinesToCircle point circle</p><p>::math::geometry::intersectionPolylines polyline1 polyline2 ?mode? ?granularity?</p><p>::math::geometry::intersectionPolylineCircle polyline circle ?mode? ?granularity?</p><p>::math::geometry::polylineCutOrigin polyline1 polyline2 ?granularity?</p><p>::math::geometry::polylineCutEnd polyline1 polyline2 ?granularity?</p><p>::math::geometry::splitPolyline polyline numberVertex</p><p>::math::geometry::enrichPolyline polyline accuracy</p><p>::math::geometry::cleanupPolyline polyline</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math::geometry</b> package is a collection of functions for computations and manipulations on two-dimensional geometrical objects, such as points, lines and polygons.</p>
<p>The geometrical objects are implemented as plain lists of coordinates. For instance a line is defined by a list of four numbers, the x- and y-coordinate of a first point and the x- and y-coordinates of a second point on the line.</p>
<p><i>Note:</i> In version 1.4.0 an inconsistency was repaired - see <i>https://core.tcl-lang.org/tcllib/tktview?name=fb4812f82b</i>. More in <b>COORDINATE SYSTEM</b></p>
<p>The various types of object are recognised by the number of coordinate pairs and the context in which they are used: a list of four elements can be regarded as an infinite line, a finite line segment but also as a polyline of one segment and a point set of two points.</p>
<p>Currently the following types of objects are distinguished:</p>
<ul> <li><i>point</i> - a list of two coordinates representing the x- and y-coordinates respectively.</li> <li><i>line</i> - a list of four coordinates, interpreted as the x- and y-coordinates of two distinct points on the line.</li> <li><i>line segment</i> - a list of four coordinates, interpreted as the x- and y-coordinates of the first and the last points on the line segment.</li> <li><i>polyline</i> - a list of an even number of coordinates, interpreted as the x- and y-coordinates of an ordered set of points.</li> <li><i>polygon</i> - like a polyline, but the implicit assumption is that the polyline is closed (if the first and last points do not coincide, the missing segment is automatically added).</li> <li><i>point set</i> - again a list of an even number of coordinates, but the points are regarded without any ordering.</li> <li><i>circle</i> - a list of three numbers, the first two are the coordinates of the centre and the third is the radius.</li>
</ul> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::geometry::+</b> <i>point1</i> <i>point2</i></dt> 
<dd>Compute the sum of the two vectors given as points and return it. The result is a vector as well.</dd> 
<dt><b>::math::geometry::-</b> <i>point1</i> <i>point2</i></dt> 
<dd>Compute the difference (point1 - point2) of the two vectors given as points and return it. The result is a vector as well.</dd> 
<dt><b>::math::geometry::p</b> <i>x</i> <i>y</i></dt> 
<dd>Construct a point from its coordinates and return it as the result of the command.</dd> 
<dt><b>::math::geometry::distance</b> <i>point1</i> <i>point2</i></dt> 
<dd>Compute the distance between the two points and return it as the result of the command. This is in essence the same as</dd>
</dl> <pre>    math::geometry::length [math::geomtry::- point1 point2]
</pre> <dl> 
<dt><b>::math::geometry::length</b> <i>point</i></dt> 
<dd>Compute the length of the vector and return it as the result of the command.</dd> 
<dt><b>::math::geometry::s*</b> <i>factor</i> <i>point</i></dt> 
<dd>Scale the vector by the factor and return it as the result of the command. This is a vector as well.</dd> 
<dt><b>::math::geometry::direction</b> <i>angle</i></dt> 
<dd>Given the angle in degrees this command computes and returns the unit vector pointing into this direction. The vector for angle == 0 points to the right (east), and for angle == 90 up (north).</dd> 
<dt><b>::math::geometry::h</b> <i>length</i></dt> 
<dd>Returns a horizontal vector on the X-axis of the specified length. Positive lengths point to the right (east).</dd> 
<dt><b>::math::geometry::v</b> <i>length</i></dt> 
<dd>Returns a vertical vector on the Y-axis of the specified length. Positive lengths point down (south).</dd> 
<dt><b>::math::geometry::between</b> <i>point1</i> <i>point2</i> <i>s</i></dt> 
<dd>Compute the point which is at relative distance <i>s</i> between the two points and return it as the result of the command. A relative distance of <b>0</b> returns <i>point1</i>, the distance <b>1</b> returns <i>point2</i>. Distances &lt; 0 or &gt; 1 extrapolate along the line between the two point.</dd> 
<dt><b>::math::geometry::octant</b> <i>point</i></dt> 
<dd>Compute the octant of the circle the point is in and return it as the result of the command. The possible results are</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>east</dd> 
<dt>[2]</dt> 
<dd>northeast</dd> 
<dt>[3]</dt> 
<dd>north</dd> 
<dt>[4]</dt> 
<dd>northwest</dd> 
<dt>[5]</dt> 
<dd>west</dd> 
<dt>[6]</dt> 
<dd>southwest</dd> 
<dt>[7]</dt> 
<dd>south</dd> 
<dt>[8]</dt> 
<dd>southeast</dd>
<dd>Each octant is the arc of the circle +/- 22.5 degrees from the cardinal direction the octant is named for.</dd></dl>
<dl> 
<dt><b>::math::geometry::rect</b> <i>nw</i> <i>se</i></dt> 
<dd>Construct a rectangle from its northwest and southeast corners and return it as the result of the command.</dd> 
<dt><b>::math::geometry::nwse</b> <i>rect</i></dt> 
<dd>Extract the northwest and southeast corners of the rectangle and return them as the result of the command (a 2-element list containing the points, in the named order).</dd> 
<dt><b>::math::geometry::angle</b> <i>line</i></dt> 
<dd>Calculate the angle from the positive x-axis to a given line (in two dimensions only).</dd>
</dl> <dl> 
<dt>list <i>line</i></dt> 
<dd>Coordinates of the line</dd>
</dl> <dl> 
<dt><b>::math::geometry::angleBetween</b> <i>vector1</i> <i>vector2</i></dt> 
<dd>Calculate the angle between two vectors (in degrees)</dd>
</dl> <dl> 
<dt>list <i>vector1</i></dt> 
<dd>First vector</dd> 
<dt>list <i>vector2</i></dt> 
<dd>Second vector</dd>
</dl> <dl> 
<dt><b>::math::geometry::inproduct</b> <i>vector1</i> <i>vector2</i></dt> 
<dd>Calculate the inner product of two vectors</dd>
</dl> <dl> 
<dt>list <i>vector1</i></dt> 
<dd>First vector</dd> 
<dt>list <i>vector2</i></dt> 
<dd>Second vector</dd>
</dl> <dl> 
<dt><b>::math::geometry::areaParallellogram</b> <i>vector1</i> <i>vector2</i></dt> 
<dd>Calculate the area of the parallellogram with the two vectors as its sides</dd>
</dl> <dl> 
<dt>list <i>vector1</i></dt> 
<dd>First vector</dd> 
<dt>list <i>vector2</i></dt> 
<dd>Second vector</dd>
</dl> <dl> 
<dt><b>::math::geometry::calculateDistanceToLine</b> <i>P</i> <i>line</i></dt> 
<dd>Calculate the distance of point P to the (infinite) line and return the result</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>line</i></dt> 
<dd>List of four numbers, the coordinates of two points on the line</dd>
</dl> <dl> 
<dt><b>::math::geometry::calculateDistanceToLineSegment</b> <i>P</i> <i>linesegment</i></dt> 
<dd>Calculate the distance of point P to the (finite) line segment and return the result.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>linesegment</i></dt> 
<dd>List of four numbers, the coordinates of the first and last points of the line segment</dd>
</dl> <dl> 
<dt><b>::math::geometry::calculateDistanceToPolyline</b> <i>P</i> <i>polyline</i></dt> 
<dd>Calculate the distance of point P to the polyline and return the result. Note that a polyline needs not to be closed.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>polyline</i></dt> 
<dd>List of numbers, the coordinates of the vertices of the polyline</dd>
</dl> <dl> 
<dt><b>::math::geometry::calculateDistanceToPolygon</b> <i>P</i> <i>polygon</i></dt> 
<dd>Calculate the distance of point P to the polygon and return the result. If the list of coordinates is not closed (first and last points differ), it is automatically closed.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>polygon</i></dt> 
<dd>List of numbers, the coordinates of the vertices of the polygon</dd>
</dl> <dl> 
<dt><b>::math::geometry::findClosestPointOnLine</b> <i>P</i> <i>line</i></dt> 
<dd>Return the point on a line which is closest to a given point.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>line</i></dt> 
<dd>List of four numbers, the coordinates of two points on the line</dd>
</dl> <dl> 
<dt><b>::math::geometry::findClosestPointOnLineSegment</b> <i>P</i> <i>linesegment</i></dt> 
<dd>Return the point on a <i>line segment</i> which is closest to a given point.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>linesegment</i></dt> 
<dd>List of four numbers, the first and last points on the line segment</dd>
</dl> <dl> 
<dt><b>::math::geometry::findClosestPointOnPolyline</b> <i>P</i> <i>polyline</i></dt> 
<dd>Return the point on a <i>polyline</i> which is closest to a given point.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>List of two numbers, the coordinates of the point</dd> 
<dt>list <i>polyline</i></dt> 
<dd>List of numbers, the vertices of the polyline</dd>
</dl> <dl> 
<dt><b>::math::geometry::lengthOfPolyline</b> <i>polyline</i></dt> 
<dd>Return the length of the <i>polyline</i> (note: it not regarded as a polygon)</dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>List of numbers, the vertices of the polyline</dd>
</dl> <dl> 
<dt><b>::math::geometry::movePointInDirection</b> <i>P</i> <i>direction</i> <i>dist</i></dt> 
<dd>Move a point over a given distance in a given direction and return the new coordinates (in two dimensions only).</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>Coordinates of the point to be moved</dd> 
<dt>double <i>direction</i></dt> 
<dd>Direction (in degrees; 0 is to the right, 90 upwards)</dd> 
<dt>list <i>dist</i></dt> 
<dd>Distance over which to move the point</dd>
</dl> <dl> 
<dt><b>::math::geometry::lineSegmentsIntersect</b> <i>linesegment1</i> <i>linesegment2</i></dt> 
<dd>Check if two line segments intersect or coincide. Returns 1 if that is the case, 0 otherwise (in two dimensions only). If an endpoint of one segment lies on the other segment (or is very close to the segment), they are considered to intersect</dd>
</dl> <dl> 
<dt>list <i>linesegment1</i></dt> 
<dd>First line segment</dd> 
<dt>list <i>linesegment2</i></dt> 
<dd>Second line segment</dd>
</dl> <dl> 
<dt><b>::math::geometry::findLineSegmentIntersection</b> <i>linesegment1</i> <i>linesegment2</i></dt> 
<dd>Find the intersection point of two line segments. Return the coordinates or the keywords &quot;coincident&quot; or &quot;none&quot; if the line segments coincide or have no points in common (in two dimensions only).</dd>
</dl> <dl> 
<dt>list <i>linesegment1</i></dt> 
<dd>First line segment</dd> 
<dt>list <i>linesegment2</i></dt> 
<dd>Second line segment</dd>
</dl> <dl> 
<dt><b>::math::geometry::findLineIntersection</b> <i>line1</i> <i>line2</i></dt> 
<dd>Find the intersection point of two (infinite) lines. Return the coordinates or the keywords &quot;coincident&quot; or &quot;none&quot; if the lines coincide or have no points in common (in two dimensions only).</dd>
</dl> <dl> 
<dt>list <i>line1</i></dt> 
<dd>First line</dd> 
<dt>list <i>line2</i></dt> 
<dd>Second line</dd>
<dd>See section <b>References</b> for details on the algorithm and math behind it.</dd></dl>
<dl> 
<dt><b>::math::geometry::polylinesIntersect</b> <i>polyline1</i> <i>polyline2</i></dt> 
<dd>Check if two polylines intersect or not (in two dimensions only).</dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>First polyline</dd> 
<dt>list <i>polyline2</i></dt> 
<dd>Second polyline</dd>
</dl> <dl> 
<dt><b>::math::geometry::polylinesBoundingIntersect</b> <i>polyline1</i> <i>polyline2</i> <i>granularity</i></dt> 
<dd>Check whether two polylines intersect, but reduce the correctness of the result to the given granularity. Use this for faster, but weaker, intersection checking. <p>How it works:</p> <p>Each polyline is split into a number of smaller polylines, consisting of granularity points each. If a pair of those smaller lines' bounding boxes intersect, then this procedure returns 1, otherwise it returns 0.</p> </dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>First polyline</dd> 
<dt>list <i>polyline2</i></dt> 
<dd>Second polyline</dd> 
<dt>int <i>granularity</i></dt> 
<dd>Number of points in each part (&lt;=1 means check every edge)</dd>
</dl> <dl> 
<dt><b>::math::geometry::intervalsOverlap</b> <i>y1</i> <i>y2</i> <i>y3</i> <i>y4</i> <i>strict</i></dt> 
<dd>Check if two intervals overlap.</dd>
</dl> <dl> 
<dt>double <i>y1,y2</i></dt> 
<dd>Begin and end of first interval</dd> 
<dt>double <i>y3,y4</i></dt> 
<dd>Begin and end of second interval</dd> 
<dt>logical <i>strict</i></dt> 
<dd>Check for strict or non-strict overlap</dd>
</dl> <dl> 
<dt><b>::math::geometry::rectanglesOverlap</b> <i>P1</i> <i>P2</i> <i>Q1</i> <i>Q2</i> <i>strict</i></dt> 
<dd>Check if two rectangles overlap.</dd>
</dl> <dl> 
<dt>list <i>P1</i></dt> 
<dd>upper-left corner of the first rectangle</dd> 
<dt>list <i>P2</i></dt> 
<dd>lower-right corner of the first rectangle</dd> 
<dt>list <i>Q1</i></dt> 
<dd>upper-left corner of the second rectangle</dd> 
<dt>list <i>Q2</i></dt> 
<dd>lower-right corner of the second rectangle</dd> 
<dt>list <i>strict</i></dt> 
<dd>choosing strict or non-strict interpretation</dd>
</dl> <dl> 
<dt><b>::math::geometry::bbox</b> <i>polyline</i></dt> 
<dd>Calculate the bounding box of a polyline. Returns a list of four coordinates: the upper-left and the lower-right corner of the box.</dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be examined</dd>
</dl> <dl> 
<dt><b>::math::geometry::overlapBBox</b> <i>polyline1</i> <i>polyline2</i> ?strict?</dt> 
<dd>Check if the bounding boxes of two polylines overlap or not. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>The first polyline</dd> 
<dt>list <i>polyline1</i></dt> 
<dd>The second polyline</dd> 
<dt>int <i>strict</i></dt> 
<dd>Whether strict overlap is to checked (1) or if the bounding boxes may touch (0, default)</dd>
</dl> <dl> 
<dt><b>::math::geometry::pointInsideBBox</b> <i>bbox</i> <i>point</i></dt> 
<dd> <p>Check if the point is inside or on the bounding box or not. Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>bbox</i></dt> 
<dd>The bounding box given as a list of x/y coordinates</dd> 
<dt>list <i>point</i></dt> 
<dd>The point to be checked</dd>
</dl> <dl> 
<dt><b>::math::geometry::cathetusPoint</b> <i>pa</i> <i>pb</i> <i>cathetusLength</i> ?location?</dt> 
<dd>Return the third point of the rectangular triangle defined by the two given end points of the hypothenusa. The triangle's side from point A (or B, if the location is given as &quot;b&quot;) to the third point is the cathetus length. If the cathetus' length is lower than the length of the hypothenusa, an empty list is returned. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>pa</i></dt> 
<dd>The starting point on hypotenuse</dd> 
<dt>list <i>pb</i></dt> 
<dd>The ending point on hypotenuse</dd> 
<dt>float <i>cathetusLength</i></dt> 
<dd>The length of the cathetus of the triangle</dd> 
<dt>string <i>location</i></dt> 
<dd>The location of the given cathetus, &quot;a&quot; means given cathetus shares point pa (default) &quot;b&quot; means given cathetus shares point pb</dd>
</dl> <dl> 
<dt><b>::math::geometry::parallel</b> <i>line</i> <i>offset</i> ?orient?</dt> 
<dd>Return a line parallel to the given line, with a distance &quot;offset&quot;. The orientation is determined by the two points defining the line. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>line</i></dt> 
<dd>The given line</dd> 
<dt>float <i>offset</i></dt> 
<dd>The distance to the given line</dd> 
<dt>string <i>orient</i></dt> 
<dd>Orientation of the new line with respect to the given line (defaults to &quot;right&quot;)</dd>
</dl> 
<dl> 
<dt><b>::math::geometry::unitVector</b> <i>line</i></dt> 
<dd>Return a unit vector from the given line or direction, if the <i>line</i> argument is a single point (then a line through the origin is assumed) Arguments:</dd>
</dl> <dl> 
<dt>list <i>line</i></dt> 
<dd>The line in question (or a single point, implying a line through the origin)</dd>
</dl> <dl> 
<dt><b>::math::geometry::pointInsidePolygon</b> <i>P</i> <i>polyline</i></dt> 
<dd>Determine if a point is completely inside a polygon. If the point touches the polygon, then the point is not completely inside the polygon.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>Coordinates of the point</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be examined</dd>
</dl> <dl> 
<dt><b>::math::geometry::pointInsidePolygonAlt</b> <i>P</i> <i>polyline</i></dt> 
<dd>Determine if a point is completely inside a polygon. If the point touches the polygon, then the point is not completely inside the polygon. <i>Note:</i> this alternative procedure uses the so-called winding number to determine this. It handles self-intersecting polygons in a &quot;natural&quot; way.</dd>
</dl> <dl> 
<dt>list <i>P</i></dt> 
<dd>Coordinates of the point</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be examined</dd>
</dl> <dl> 
<dt><b>::math::geometry::rectangleInsidePolygon</b> <i>P1</i> <i>P2</i> <i>polyline</i></dt> 
<dd>Determine if a rectangle is completely inside a polygon. If polygon touches the rectangle, then the rectangle is not complete inside the polygon.</dd>
</dl> <dl> 
<dt>list <i>P1</i></dt> 
<dd>Upper-left corner of the rectangle</dd> 
<dt>list <i>P2</i></dt> 
<dd>Lower-right corner of the rectangle  </dd> 
<dt>list <i>polygon</i></dt> 
<dd>The polygon in question</dd>
</dl> <dl> 
<dt><b>::math::geometry::areaPolygon</b> <i>polygon</i></dt> 
<dd>Calculate the area of a polygon.</dd>
</dl> <dl> 
<dt>list <i>polygon</i></dt> 
<dd>The polygon in question</dd>
</dl> <dl> 
<dt><b>::math::geometry::translate</b> <i>vector</i> <i>polyline</i></dt> 
<dd>Translate a polyline over a given vector</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Translation vector</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be translated</dd>
</dl> <dl> 
<dt><b>::math::geometry::rotate</b> <i>angle</i> <i>polyline</i></dt> 
<dd>Rotate a polyline over a given angle (degrees) around the origin</dd>
</dl> <dl> 
<dt>list <i>angle</i></dt> 
<dd>Angle over which to rotate the polyline (degrees)</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be rotated</dd>
</dl> <dl> 
<dt><b>::math::geometry::rotateAbout</b> <i>p</i> <i>angle</i> <i>polyline</i></dt> 
<dd>Rotate a polyline around a given point p and return the new polyline. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>p</i></dt> 
<dd>The point of rotation</dd> 
<dt>float <i>angle</i></dt> 
<dd>The angle over which to rotate the polyline (degrees)</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be rotated</dd>
</dl> <dl> 
<dt><b>::math::geometry::reflect</b> <i>angle</i> <i>polyline</i></dt> 
<dd>Reflect a polyline in a line through the origin at a given angle (degrees) to the x-axis</dd>
</dl> <dl> 
<dt>list <i>angle</i></dt> 
<dd>Angle of the line of reflection (degrees)</dd> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be reflected</dd>
</dl> <dl> 
<dt><b>::math::geometry::degToRad</b> <i>angle</i></dt> 
<dd>Convert from degrees to radians</dd>
</dl> <dl> 
<dt>list <i>angle</i></dt> 
<dd>Angle in degrees</dd>
</dl> <dl> 
<dt><b>::math::geometry::radToDeg</b> <i>angle</i></dt> 
<dd>Convert from radians to degrees</dd>
</dl> <dl> 
<dt>list <i>angle</i></dt> 
<dd>Angle in radians</dd>
</dl> <dl> 
<dt><b>::math::geometry::circle</b> <i>centre</i> <i>radius</i></dt> 
<dd>Convenience procedure to create a circle from a point and a radius.</dd>
</dl> <dl> 
<dt>list <i>centre</i></dt> 
<dd>Coordinates of the circle centre</dd> 
<dt>list <i>radius</i></dt> 
<dd>Radius of the circle</dd>
</dl> <dl> 
<dt><b>::math::geometry::circleTwoPoints</b> <i>point1</i> <i>point2</i></dt> 
<dd>Convenience procedure to create a circle from two points on its circumference The centre is the point between the two given points, the radius is half the distance between them.</dd>
</dl> <dl> 
<dt>list <i>point1</i></dt> 
<dd>First point</dd> 
<dt>list <i>point2</i></dt> 
<dd>Second point</dd>
</dl> <dl> 
<dt><b>::math::geometry::pointInsideCircle</b> <i>point</i> <i>circle</i></dt> 
<dd>Determine if the given point is inside the circle or on the circumference (1) or outside (0).</dd>
</dl> <dl> 
<dt>list <i>point</i></dt> 
<dd>Point to be checked</dd> 
<dt>list <i>circle</i></dt> 
<dd>Circle that may or may not contain the point</dd>
</dl> <dl> 
<dt><b>::math::geometry::lineIntersectsCircle</b> <i>line</i> <i>circle</i></dt> 
<dd>Determine if the given line intersects the circle or touches it (1) or does not (0).</dd>
</dl> <dl> 
<dt>list <i>line</i></dt> 
<dd>Line to be checked</dd> 
<dt>list <i>circle</i></dt> 
<dd>Circle that may or may not be intersected</dd>
</dl> <dl> 
<dt><b>::math::geometry::lineSegmentIntersectsCircle</b> <i>segment</i> <i>circle</i></dt> 
<dd>Determine if the given line segment intersects the circle or touches it (1) or does not (0).</dd>
</dl> <dl> 
<dt>list <i>segment</i></dt> 
<dd>Line segment to be checked</dd> 
<dt>list <i>circle</i></dt> 
<dd>Circle that may or may not be intersected</dd>
</dl> <dl> 
<dt><b>::math::geometry::intersectionLineWithCircle</b> <i>line</i> <i>circle</i></dt> 
<dd>Determine the points at which the given line intersects the circle. There can be zero, one or two points. (If the line touches the circle or is close to it, then one point is returned. An arbitrary margin of 1.0e-10 times the radius is used to determine this situation.)</dd>
</dl> <dl> 
<dt>list <i>line</i></dt> 
<dd>Line to be checked</dd> 
<dt>list <i>circle</i></dt> 
<dd>Circle that may or may not be intersected</dd>
</dl> <dl> 
<dt><b>::math::geometry::intersectionCircleWithCircle</b> <i>circle1</i> <i>circle2</i></dt> 
<dd>Determine the points at which the given two circles intersect. There can be zero, one or two points. (If the two circles touch the circle or are very close, then one point is returned. An arbitrary margin of 1.0e-10 times the mean of the radii of the two circles is used to determine this situation.)</dd>
</dl> <dl> 
<dt>list <i>circle1</i></dt> 
<dd>First circle</dd> 
<dt>list <i>circle2</i></dt> 
<dd>Second circle</dd>
</dl> <dl> 
<dt><b>::math::geometry::tangentLinesToCircle</b> <i>point</i> <i>circle</i></dt> 
<dd>Determine the tangent lines from the given point to the circle. There can be zero, one or two lines. (If the point is on the cirucmference or very close to the circle, then one line is returned. An arbitrary margin of 1.0e-10 times the radius of the circle is used to determine this situation.)</dd>
</dl> <dl> 
<dt>list <i>point</i></dt> 
<dd>Point in question</dd> 
<dt>list <i>circle</i></dt> 
<dd>Circle to which the tangent lines are to be determined</dd>
</dl> <dl> 
<dt><b>::math::geometry::intersectionPolylines</b> <i>polyline1</i> <i>polyline2</i> ?mode? ?granularity?</dt> 
<dd>Return the first point or all points where the two polylines intersect. If the number of points in the polylines is large, you can use the granularity to get an approximate answer faster. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>The first polyline</dd> 
<dt>list <i>polyline2</i></dt> 
<dd>The second polyline</dd> 
<dt>string <i>mode</i></dt> 
<dd>Whether to return only the first (default) or to return all intersection points (&quot;all&quot;)</dd> 
<dt>int <i>granularity</i></dt> 
<dd>The number of points that will be skipped plus 1 in the search for intersection points (1 or smaller means an exact answer is returned)</dd>
</dl> <dl> 
<dt><b>::math::geometry::intersectionPolylineCircle</b> <i>polyline</i> <i>circle</i> ?mode? ?granularity?</dt> 
<dd>Return the first point or all points where the polyline intersects the circle. If the number of points in the polyline is large, you can use the granularity to get an approximate answer faster. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline that may intersect the circle</dd> 
<dt>list <i>circle</i></dt> 
<dd>The circle in question</dd> 
<dt>string <i>mode</i></dt> 
<dd>Whether to return only the first (default) or to return all intersection points (&quot;all&quot;)</dd> 
<dt>int <i>granularity</i></dt> 
<dd>The number of points that will be skipped plus 1 in the search for intersection points (1 or smaller means an exact answer is returned)</dd>
</dl> <dl> 
<dt><b>::math::geometry::polylineCutOrigin</b> <i>polyline1</i> <i>polyline2</i> ?granularity?</dt> 
<dd>Return the part of the first polyline from the origin up to the first intersection with the second. If the number of points in the polyline is large, you can use the granularity to get an approximate answer faster. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>The first polyline (from which a part is to be returned)</dd> 
<dt>list <i>polyline2</i></dt> 
<dd>The second polyline</dd> 
<dt>int <i>granularity</i></dt> 
<dd>The number of points that will be skipped plus 1 in the search for intersection points (1 or smaller means an exact answer is returned)</dd>
</dl> <dl> 
<dt><b>::math::geometry::polylineCutEnd</b> <i>polyline1</i> <i>polyline2</i> ?granularity?</dt> 
<dd>Return the part of the first polyline from the last intersection point with the second to the end. If the number of points in the polyline is large, you can use the granularity to get an approximate answer faster. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline1</i></dt> 
<dd>The first polyline (from which a part is to be returned)</dd> 
<dt>list <i>polyline2</i></dt> 
<dd>The second polyline</dd> 
<dt>int <i>granularity</i></dt> 
<dd>The number of points that will be skipped plus 1 in the search for intersection points (1 or smaller means an exact answer is returned)</dd>
</dl> <dl> 
<dt><b>::math::geometry::splitPolyline</b> <i>polyline</i> <i>numberVertex</i></dt> 
<dd>Split the poyline into a set of polylines where each separate polyline holds &quot;numberVertex&quot; vertices between the two end points. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be split up</dd> 
<dt>int <i>numberVertex</i></dt> 
<dd>The number of &quot;internal&quot; vertices</dd>
</dl> <dl> 
<dt><b>::math::geometry::enrichPolyline</b> <i>polyline</i> <i>accuracy</i></dt> 
<dd>Split up each segment of a polyline into a number of smaller segments and return the result. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be refined</dd> 
<dt>int <i>accuracy</i></dt> 
<dd>The number of subsegments to be created</dd>
</dl> <dl> 
<dt><b>::math::geometry::cleanupPolyline</b> <i>polyline</i></dt> 
<dd>Remove duplicate neighbouring vertices and return the result. <p>Arguments:</p> </dd>
</dl> <dl> 
<dt>list <i>polyline</i></dt> 
<dd>The polyline to be cleaned up</dd>
</dl> <h2>COORDINATE SYSTEM</h2>
<p>The coordinate system used by the package is the ordinary cartesian system, where the positive x-axis is directed to the right and the positive y-axis is directed upwards. Angles and directions are defined with respect to the positive x-axis in a counter-clockwise direction, so that an angle of 90 degrees is the direction of the positive y-axis. Note that the Tk canvas coordinates differ from this, as there the origin is located in the upper left corner of the window. Up to and including version 1.3, the direction and octant procedures of this package used this convention inconsistently.</p> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>Polygon Intersection</i> [http:/wiki.tcl.tk/12070]</dd> 
<dt>[2]</dt> 
<dd><i>http://en.wikipedia.org/wiki/Line-line_intersection</i></dd> 
<dt>[3]</dt> 
<dd><i>http://local.wasp.uwa.edu.au/~pbourke/geometry/lineline2d/</i></dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: geometry</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>angle, distance, line, math, plane geometry, point</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2001 by Ideogramic ApS and other parties
Copyright (c) 2010 by Andreas Kupries
Copyright (c) 2010 by Kevin Kenny
Copyright (c) 2018 by Arjen Markus
Copyright (c) 2020 by Manfred Rosenberger
</pre>
