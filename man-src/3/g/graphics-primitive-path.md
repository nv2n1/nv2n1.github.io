---
title: "Graphics::Primitive::Path(3)"
name: "graphics-primitive-path"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-path/"
description: "Graphics::Primitive::Path – Collection of primitives"
---

<p>Graphics::Primitive::Path – Collection of primitives</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Path is a shape defined by a list of primitives.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Path;
  my $path = Graphics::Primitive::Path-&gt;new();
  $path-&gt;add_primitive($line);
  $path-&gt;move_to($point);</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Path</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>add_primitive ($prim)</i></dt> 
<dd>Add a primitive to this Path.</dd> 
<dt><i>arc ($radius, </i><i>$start</i><i>, </i><i>$end</i><i>, [ </i><i>$skip_line_to</i><i> ])</i></dt> 
<dd> <pre>  $path-&gt;arc($radius, $start_angle_in_radians, $end_angle_in_radians);
    </pre> <p>Draw an arc based at the current point with the given radius from the given start angle to the given end angle. <b>A line will be drawn from the</b> <b>current_point to the start point of the described arc. If you do not want</b> <b>this to happen, supply a true value as the last argument.</b></p> </dd> 
<dt><i>clear_current_point</i></dt> 
<dd>Clears the current point on this Path.</dd> 
<dt><i>clear_primitives</i></dt> 
<dd>Clears all primitives from this Path. NOTE: This does not clear the current point.</dd> 
<dt><i>close_path</i></dt> 
<dd>Close the current path by drawing a line from the <i>current_point</i> back to the first point in the path.</dd> 
<dt><i>contiguous</i></dt> 
<dd>Flag this path as being contiguous at this point. Continuity is important so some path-based drivers such as Cairo. You should not mess with this attribute unless you know what you are doing. It's used for driver hinting.</dd> 
<dt><i>current_point</i></dt> 
<dd>Returns the current -- or last -- point on this Path.</dd> 
<dt><i>curve_to ($control1, </i><i>$control2</i><i>, </i><i>$end</i><i>)</i></dt> 
<dd>Creates a cubic Bézier curve from the current point to the $end point using $control1 and $control2 as control points.</dd> 
<dt><i>ellipse ($width, </i><i>$height</i><i>, [ </i><i>$skip_line_to</i><i> ])</i></dt> 
<dd>Creates an ellipse at the current point with the specified width and height. Optional last argument, if true, skips drawing a line to the ellipse's starting point.</dd> 
<dt><i>get_points</i></dt> 
<dd>Get this path as a series of points.</dd> 
<dt><i>get_primitive</i></dt> 
<dd>Returns the primitive at the specified offset.</dd> 
<dt><i>hints</i></dt> 
<dd>List of hint hashrefs. This hint arrayref matches the primitives arrayref one-to-one. Hints are tidbits of information that may assist drivers in optimizing (or successfully handling) primitives in this path's list. You should not mess with this structure unless you know what you are doing.</dd> 
<dt><i>line_to ($point | </i><i>$x</i><i>, </i><i>$y</i><i>)</i></dt> 
<dd>Draw a line from the current point to the one provided. Accepts either a Geoemetry::Primitive::Point or two arguments for x and y.</dd> 
<dt><i>move_to ($point | </i><i>$x</i><i>, </i><i>$y</i><i>)</i></dt> 
<dd>Move the current point to the one specified. This will not add any primitives to the path. Accepts either a Geoemetry::Primitive::Point or two arguments for x and y.</dd> 
<dt><i>primitive_count</i></dt> 
<dd>Returns the number of primitives on this Path.</dd> 
<dt><i>rectangle ($width, </i><i>$height</i><i>)</i></dt> 
<dd>Draw a rectangle at <i>current_position</i> of the specified width and height.</dd> 
<dt><i>rel_curve_to ($x1, </i><i>$y1</i><i>, </i><i>$x2</i><i>, </i><i>$y2</i><i>, </i><i>$x3</i><i>, </i><i>$y3</i><i>)</i></dt> 
<dd>Creates a cubic Bézier curve from the current point using the provided values as offsets:  <pre>  start = current point
  control1 = current point + $x1,$y1
  control1 = current point + $x2,$y2
  end = current point + $x3,$y3
    </pre> </dd> 
<dt><i>rel_line_to ($x_amount, </i><i>$y_amount</i><i>)</i></dt> 
<dd>Draw a line by adding the supplied x and y values to the current one. For example if the current point is 5,5 then calling rel_line_to(2, 2) would draw a line from the current point to 7,7.</dd> 
<dt><i>rel_move_to ($x_amount, </i><i>$y_amount</i><i>)</i></dt> 
<dd>Move to a new point by adding the supplied x and y values to the current ones.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
