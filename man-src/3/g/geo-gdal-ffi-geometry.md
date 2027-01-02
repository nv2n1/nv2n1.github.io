---
title: "Geo::GDAL::FFI::Geometry(3)"
name: "geo-gdal-ffi-geometry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-geometry/"
description: "Geo::GDAL::FFI::Geometry – A GDAL geometry"
---

<p>Geo::GDAL::FFI::Geometry – A GDAL geometry</p>   <h2>METHODS</h2> <h3>new</h3>
<pre> my $geom = Geo::GDAL::FFI::Geometry-&gt;new($geometry_type);
</pre>
<p>$type must be one of <b>Geo::GDAL::FFI::GeometryTypes()</b>.</p>

<pre> my $geom = Geo::GDAL::FFI::Geometry-&gt;new($format, $arg, $sr);
</pre>
<p>$format must be one of <b>Geo::GDAL::FFI::GeometryFormats()</b>, e.g., 'WKT'.</p>
<p>$sr should be a SpatialRef object if given.</p> <h3>Clone</h3>
<pre> my $geom2 = $geom1-&gt;Clone;
</pre>
<p>Clones this geometry and returns the clone.</p> <h3>GetType</h3>
<pre> my $type = $geom-&gt;GetType($mode);
</pre>
<p>Returns the type of this geometry. If $mode (optional) is 'flatten', returns the type without Z, M, or ZM postfix.</p> <h3>GetPointCount</h3>
<p>Returns the point count of this geometry.</p> <h3>SetPoint</h3>
<pre> $point-&gt;SetPoint($x, $y, $z, $m);
</pre>
<p>Set the coordinates of a point geometry. The usage of $z and $m in the method depend on the actual 3D or measured status of the point.</p>

<pre> $point-&gt;SetPoint([$x, $y, $z, $m]);
</pre>
<p>Set the coordinates of a point geometry. The usage of $z and $m in the method depend on the actual 3D or measured status of the geometry.</p>

<pre> $geom-&gt;SetPoint($i, $x, $y, $z, $m);
</pre>
<p>Set the coordinates of the ith (zero based index) point in a curve geometry. The usage of $z and $m in the method depend on the actual 3D or measured status of the geometry.</p>
<p>Note that setting the nth point of a curve creates all points 0..n-2 unless they exist.</p>

<pre> $geom-&gt;SetPoint($i, $coords);
</pre>
<p>Set the coordinates of the ith (zero based index) point in this curve. $coords must be a reference to an array of the coordinates. The usage of $z and $m in the method depend on the 3D or measured status of the geometry.</p>
<p>Note that setting the nth point of a curve may create all points 0..n-2.</p> <h3>GetPoint</h3>
<pre> my $coords = $geom-&gt;GetPoint($i);
</pre>
<p>Get the coordinates of the ith (zero based index) point in this curve. This method can also be used to set the coordinates of a point geometry and then the $i must be zero if it is given.</p>
<p>Returns the coordinates either as a list or a reference to an anonymous array depending on the context. The coordinates contain $z and $m depending on the 3D or measured status of the geometry.</p> <h3>GetPoints</h3>
<pre> my $points = $geom-&gt;GetPoints;
</pre>
<p>Returns the coordinates of the vertices of this geometry in an obvious array based data structure. Note that different geometry types have similar data structures.</p> <h3>SetPoints</h3>
<pre> $geom-&gt;SetPoints($points);
</pre>
<p>Sets the coordinates of the vertices of this geometry from an obvious array based data structure. Note that different geometry types may have similar data structures. If the geometry contains subgeometries (like polygon contains rings for example), the data structure is assumed to adhere to this structure. Uses SetPoint and may thus add points to curves.</p> <h3>GetGeometryCount</h3>
<pre> my $num_geometries = $geom-&gt;GetGeometryCount;
</pre> <h3>GetGeometry</h3>
<pre> my $outer_ring = $polygon-&gt;GetGeometry(0);
</pre>
<p>Returns the ith subgeometry (zero based index) in this geometry. The returned geometry object is only a wrapper to the underlying C++ reference and thus changing that geometry will change the parent.</p> <h3>AddGeometry</h3>
<pre> $polygon-&gt;AddGeometry($ring);
</pre> <h3>RemoveGeometry</h3>
<pre> $geom-&gt;RemoveGeometry($i);
</pre> <h3>ExportToWKT($variant)</h3>
<pre> my $wkt = $geom-&gt;ExportToWKT($variant);
</pre>
<p>Returns the geometry as WKT. $variant is optional (default is 'ISO').</p> <h3>AsText</h3>
<p>Alias to ExportToWKT.</p> <h3>ExportToGML(%options)</h3>
<pre> my $gml = $geom-&gt;ExportToGML(%options);
</pre>
<p>Returns the geometry as GML string. %options may contain options as described in GDAL documentation.</p> <h3>ExportToJSON(%options)</h3>
<pre> my $json = $geom-&gt;ExportToJSON(%options);
</pre>
<p>Returns the geometry as JSON string. %options may contain options as described in GDAL documentation.</p> <h3>Intersects</h3> <h3>Equals</h3> <h3>Disjoint</h3> <h3>Touches</h3> <h3>Crosses</h3> <h3>Within</h3> <h3>Contains</h3> <h3>Overlaps</h3> <h3>Boundary</h3> <h3>ConvexHull</h3> <h3>ConcaveHull($ratio, $allow_holes)</h3>
<p>Generates a concave hull of the input geometry.</p>
<p>If $ratio is undefined then it defaults to 0.001 as a value of 0 can result in unusual segments.</p> <h3>Buffer</h3> <h3>Intersection</h3> <h3>Union</h3> <h3>UnaryUnion</h3> <h3>Difference</h3> <h3>SymDifference</h3> <h3>Distance</h3> <h3>Distance3D</h3> <h3>Length</h3> <h3>Area</h3> <h3>Centroid</h3> <h3>Empty</h3> <h3>IsEmpty</h3> <h3>IsValid</h3> <h3>IsSimple</h3> <h3>IsRing</h3> <h3>Segmentize</h3>
<p>$geom-&gt;Segmentize($max_length)</p>
<p>Requires GEOS 3.10.</p> <h3>GetEnvelope</h3>
<p>Returns a four element array reference containing [Xmin, Xmax, Ymin, Ymax].</p> <h3>GetEnvelope3D</h3>
<p>Returns a six element array reference containing [Xmin, Xmax, Ymin, Ymax, Zmin, Zmax].</p> <h3>GetExtent</h3>
<p>Returns a four element array reference containing [Xmin, Ymin, Xmax, Ymax].</p>
<p>This and GetExtent3D are convenience methods given many systems need data in the order x1,y1,x2,y2. The order is also consistent with the Geo::GDAL::FFI::Layer GetExtent method.</p> <h3>GetExtent3D</h3>
<p>Returns a six element array reference containing [Xmin, Ymin, Zmin, Xmax, Ymax, Zmax].</p> <h3>MakeValid(%options)</h3>
<pre> my $valid_geom = $geom-&gt;MakeValid(%options);
</pre>
<p>Attempts to make an invalid geometry valid and returns that. %options may contain options as described in GDAL documentation.</p>
<p>Requires GDAL version &gt;= 3.0</p> <h3><b>Normalize()</b></h3>
<pre> my $normalized_geom = $geom-&gt;Normalize();
</pre>
<p>Attempts to bring geometry into normalized/canonical form.</p>
<p>Requires GDAL version &gt;= 3.3</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
