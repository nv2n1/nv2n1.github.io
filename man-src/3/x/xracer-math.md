---
title: "XRacer::Math(3)"
name: "xracer-math"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xracer-math/"
description: "XRacer::Math – Library of miscellaneous 3D math functions used by XRacer tools."
---

<p>XRacer::Math – Library of miscellaneous 3D math functions used by XRacer tools.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XRacer::Math;
  Basic mathematics:
  $midpoint = midpoint (@vertices);
  $normalize_vector = normalize ($vector);
  $magnitude = magnitude ($vector);
  $magnitude = magnitude_in_direction ($v1, $v2);
  $angle = angle_between ($v1, $v2);
  $vector = multiply_scalar_vector ($scalar, $vector);
  $matrix = matrix_multiply ($a, $b);
  $vector = matrix_vector_multiply ($m, $v);
  $sum = sum_vectors (@vectors);
  $vector = subtract_vectors ($vector1, $vector2);
  ($min_x, $max_x, $min_y, $max_y, $min_z, $max_z) = bbox (@vertices);
  Dot products and cross products:
  $product = dot_product ($vector1, $vector2);
  $vector = cross_product ($vector1, $vector2);
  Distances:
  $distance = distance ($point1, $point2);
  $distance = distance_point_to_line ($line, $point);
  $distance = distance_point_to_plane ($plane, $point);
  $distance = minimum_distance_between_two_lines ($line1, $line2);
  Planes:
  $plane = plane_coefficients ($point1, $point2, $point3);
  $boolean_result = is_coplanar ($point1, $point2, $point3, $point4);
  $normal = normal ($plane);
  $unit_normal = unit_normal ($plane);
  $line = intersection_of_two_planes ($plane1, $plane2);
  $point = intersection_line_and_plane ($plane, $line);
  ($inside_face, $outside_face) = split_convex_face_in_place ($face, $plane);
  Line segments:
  $lineseg = line_segment ($point1, $point2);
  Cylinders:
  $boolean_result = line_intersects_cylinder ($line, $cylinder);</code></pre><h2>DESCRIPTION</h2>
<p>This library contains miscellaneous functions which are used by the XRacer track building tools. The functions perform various 3D mathematical operations on points (vertices), vectors, lines and planes.</p>
<p>Points or vertices are represented by a reference to an array containing three elements. That is to say, to initialize a point, do this:</p>

<pre>  $point = [ $x, $y, $z ];
</pre>
<p>Vectors are represented by a reference to an array containing three elements:</p>

<pre>  $vector = [ $dx, $dy, $dz ];
</pre>
<p>Lines are represented by the formula:</p>

<pre>  p + t.v
</pre>
<p>where p is a point on the line and v is a vector parallel to the line. Therefore a line is simply a reference to a hash containing the point and vector:</p>

<pre>  $line = {'p' =&gt; $point, 'v' =&gt; $vector};
</pre>
<p>A line segment is represented by the formula:</p>

<pre>  p + t.v where a &lt;= t &lt;= b
</pre>
<p>implying the following representation:</p>

<pre>  $lineseg = { 'p' =&gt; $point, 'v' =&gt; $vector, 'a' =&gt; $a, 'b' =&gt; $b };
</pre>
<p>Notice that you can use a line segment wherever you would use a line.</p>
<p>Cylinders are represented by the hash reference:</p>

<pre>  $cylinder = { 'radius' =&gt; $radius,
                'p' =&gt; $point, 'v' =&gt; $vector, 'a' =&gt; $a, 'b' =&gt; $b };
</pre>
<p>where $radius is the radius of the cylinder, and the other fields are a line segment running from the midpoint of one end of the cylinder to the midpoint of the other end of the cylinder. In other words, a cylinder is simply a line segment with added radius field.</p>
<p>Planes are represented by the formula:</p>

<pre>  ax + by + cz + d = 0
</pre>
<p>where a, b, c and d are coefficients which uniquely define the plane. A plane is a reference to an array containing these four constants:</p>

<pre>  $plane = [ $a, $b, $c, $d ];
</pre>
<p>Use the &quot;plane_coefficients&quot; function to compute the four coefficients of a plane, given any three points (not colinear) on the plane.</p>
<p>The following page was enormously useful in working out these formulae: &quot;http://www.magic-software.com/ComputerGraphics.html&quot;</p> <h2>PACKAGE FUNCTIONS</h2>
<dl> 
<dt>$midpoint = midpoint (@vertices);</dt> 
<dd>Compute the midpoint (average) of a list of vertices.</dd> 
<dt>$distance = distance ($point1, $point2);</dt> 
<dd>Compute the distance between two points.</dd> 
<dt>$plane = plane_coefficients ($point1, $point2, $point3);</dt> 
<dd>Compute the four coefficients of a plane. The three points given as parameters lie on the plane, but must not be colinear. Returns a reference to the array of four coefficients.</dd> 
<dt>$boolean_result = is_coplanar ($point1, $point2, $point3, $point4);</dt> 
<dd>Return true if the four points given are coplanar.</dd> 
<dt>$distance = distance_point_to_line ($line, $point);</dt> 
<dd>Compute the shortest distance from a point to a line.</dd> 
<dt>$distance = distance_point_to_plane ($plane, $point);</dt> 
<dd>Compute the shortest distance from a point to a plane. This function preserves the sign of the distance, so $distance will be <i>positive</i> if the point is above/inside the plane and <i>negative</i> if the point is below/outside the plane.</dd> 
<dt>$normal = normal ($plane);</dt> 
<dd>Compute the normal vector to the plane. This vector is not unit length (see the &quot;unit_normal&quot; function for that).</dd> 
<dt>$unit_normal = unit_normal ($plane);</dt> 
<dd>Compute the unit length normal vector to a plane.</dd> 
<dt>$normalize_vector = normalize ($vector);</dt> 
<dd>Take a vector and return a normalized vector, of unit length.</dd> 
<dt>$magnitude = magnitude ($vector);</dt> 
<dd>Return the magnitude of a vector.</dd> 
<dt>$magnitude = magnitude_in_direction ($v1, $v2);</dt> 
<dd>Compute the magnitude of vector v1 in direction vector v2. If v1 == v2, then this returns 1. If v1 = -v2, this returns -1. If v1 is perpendicular to v2, this returns 0.</dd> 
<dt>$angle = angle_between ($v1, $v2);</dt> 
<dd>Return the angle (in radians) between two vectors.</dd> 
<dt>$vector = multiply_scalar_vector ($scalar, $vector);</dt> 
<dd>Multiply a scalar and a vector and return the result.</dd> 
<dt>$matrix = matrix_multiply ($a, $b);</dt> 
<dd>Multiply two matrices 4x4 together. The resulting matrix is returned.</dd> 
<dt>$vector = matrix_vector_multiply ($m, $v);</dt> 
<dd>Multiply a 4x1 vector and a 4x4 matrix together. The resulting 4x1 vector is returned.</dd> 
<dt>$sum = sum_vectors (@vectors);</dt> 
<dd>Sum a collection of vectors and return the result.</dd> 
<dt>$line = intersection_of_two_planes ($plane1, $plane2);</dt> 
<dd>Compute the intersection (a line) of two planes. If the two planes are coplanar or parallel, then this function will return undef.</dd> 
<dt>$point = intersection_line_and_plane ($plane, $line);</dt> 
<dd>Compute the intersection of a line with a plane. This returns a point. If the line and plane are parallel, it returns undef.</dd> 
<dt>($inside_face, $outside_face) = split_convex_face_in_place ($face, $plane);</dt> 
<dd>Given a convex face, specified as follows:  <pre>  $face = [ $vertex0, $vertex1, ... ];
    </pre> <p>we split the face into two faces. The first face returned is inside the plane. The second face returned is outside the plane.</p> </dd> 
<dt>$vector = subtract_vectors ($vector1, $vector2);</dt> 
<dd>Compute: &quot;$vector1 - $vector2&quot;, and return the resulting vector.</dd> 
<dt>($min_x, $max_x, $min_y, $max_y, $min_z, $max_z) = bbox (@vertices);</dt> 
<dd>Construct the bounding box (minima and maxima of each coordinate) of a list of vertices.</dd> 
<dt>$product = dot_product ($vector1, $vector2);</dt> 
<dd>Compute the dot product (a scalar number) of the two vector arguments.</dd> 
<dt>$vector = cross_product ($vector1, $vector2);</dt> 
<dd>Compute the cross product (a vector) of the two vector arguments.</dd> 
<dt>$distance = minimum_distance_between_two_lines ($line1, $line2);</dt> 
<dd>Compute the minimum distance between two lines.</dd> 
<dt>$lineseg = line_segment ($point1, $point2);</dt> 
<dd>Construct a line segment from $point1 to $point2.</dd> 
<dt>$boolean_result = line_intersects_cylinder ($line, $cylinder);</dt> 
<dd>Returns true if the $line intersects the $cylinder at any point.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Richard W.M. Jones, &lt;rich@annexia.org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>XRacer is copyright (C) 1999-2000 Richard W.M. Jones (rich@annexia.org) and other contributors listed in the AUTHORS file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>xracer</b>(6).</p>
