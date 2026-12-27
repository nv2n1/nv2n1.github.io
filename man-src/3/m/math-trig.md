---
title: "Math::Trig(3)"
name: "math-trig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-trig/"
description: "Math::Trig – trigonometric functions"
---

<p>Math::Trig – trigonometric functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::Trig;
    $x = tan(0.9);
    $y = acos(3.7);
    $z = asin(2.4);
    $halfpi = pi/2;
    $rad = deg2rad(120);
    # Import constants pi2, pi4, pip2, pip4 (2*pi, 4*pi, pi/2, pi/4).
    use Math::Trig ':pi';
    # Import the conversions between cartesian/spherical/cylindrical.
    use Math::Trig ':radial';
        # Import the great circle formulas.
    use Math::Trig ':great_circle';</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Math::Trig&quot; defines many trigonometric functions not defined by the core Perl which defines only the sin() and cos(). The constant <b>pi</b> is also defined as are a few convenience functions for angle conversions, and <i>great circle formulas</i> for spherical movement.</p> <h2>ANGLES</h2>
<p>All angles are defined in radians, except where otherwise specified (for example in the deg/rad conversion functions).</p> <h2>TRIGONOMETRIC FUNCTIONS</h2>
<p>The tangent</p>
<dl> 
<dt><b>tan</b></dt> 

</dl>
<p>The cofunctions of the sine, cosine, and tangent (cosec/csc and cotan/cot are aliases)</p>
<p><b>csc</b>, <b>cosec</b>, <b>sec</b>, <b>sec</b>, <b>cot</b>, <b>cotan</b></p>
<p>The arcus (also known as the inverse) functions of the sine, cosine, and tangent</p>
<p><b>asin</b>, <b>acos</b>, <b>atan</b></p>
<p>The principal value of the arc tangent of y/x</p>
<p><b>atan2</b>(y, x)</p>
<p>The arcus cofunctions of the sine, cosine, and tangent (acosec/acsc and acotan/acot are aliases). Note that atan2(0, 0) is not well-defined.</p>
<p><b>acsc</b>, <b>acosec</b>, <b>asec</b>, <b>acot</b>, <b>acotan</b></p>
<p>The hyperbolic sine, cosine, and tangent</p>
<p><b>sinh</b>, <b>cosh</b>, <b>tanh</b></p>
<p>The cofunctions of the hyperbolic sine, cosine, and tangent (cosech/csch and cotanh/coth are aliases)</p>
<p><b>csch</b>, <b>cosech</b>, <b>sech</b>, <b>coth</b>, <b>cotanh</b></p>
<p>The area (also known as the inverse) functions of the hyperbolic sine, cosine, and tangent</p>
<p><b>asinh</b>, <b>acosh</b>, <b>atanh</b></p>
<p>The area cofunctions of the hyperbolic sine, cosine, and tangent (acsch/acosech and acoth/acotanh are aliases)</p>
<p><b>acsch</b>, <b>acosech</b>, <b>asech</b>, <b>acoth</b>, <b>acotanh</b></p>
<p>The trigonometric constant <b>pi</b> and some of handy multiples of it are also defined.</p>
<p><b>pi, pi2, pi4, pip2, pip4</b></p> <h3>ERRORS DUE TO DIVISION BY ZERO</h3>
<p>The following functions</p>

<pre>    acoth
    acsc
    acsch
    asec
    asech
    atanh
    cot
    coth
    csc
    csch
    sec
    sech
    tan
    tanh
</pre>
<p>cannot be computed for all arguments because that would mean dividing by zero or taking logarithm of zero. These situations cause fatal runtime errors looking like this</p>

<pre>    cot(0): Division by zero.
    (Because in the definition of cot(0), the divisor sin(0) is 0)
    Died at ...
</pre>
<p>or</p>

<pre>    atanh(-1): Logarithm of zero.
    Died at...
</pre>
<p>For the &quot;csc&quot;, &quot;cot&quot;, &quot;asec&quot;, &quot;acsc&quot;, &quot;acot&quot;, &quot;csch&quot;, &quot;coth&quot;, &quot;asech&quot;, &quot;acsch&quot;, the argument cannot be 0 (zero). For the &quot;atanh&quot;, &quot;acoth&quot;, the argument cannot be 1 (one). For the &quot;atanh&quot;, &quot;acoth&quot;, the argument cannot be -1 (minus one). For the &quot;tan&quot;, &quot;sec&quot;, &quot;tanh&quot;, &quot;sech&quot;, the argument cannot be <i>pi/2 + k *</i> <i>pi</i>, where <i>k</i> is any integer.</p>
<p>Note that atan2(0, 0) is not well-defined.</p> <h3>SIMPLE (REAL) ARGUMENTS, COMPLEX RESULTS</h3>
<p>Please note that some of the trigonometric functions can break out from the <b>real axis</b> into the <b>complex plane</b>. For example asin(2) has no definition for plain real numbers but it has definition for complex numbers.</p>
<p>In Perl terms this means that supplying the usual Perl numbers (also known as scalars, please see perldata) as input for the trigonometric functions might produce as output results that no more are simple real numbers: instead they are complex numbers.</p>
<p>The &quot;Math::Trig&quot; handles this by using the &quot;Math::Complex&quot; package which knows how to handle complex numbers, please see Math::Complex for more information. In practice you need not to worry about getting complex numbers as results because the &quot;Math::Complex&quot; takes care of details like for example how to display complex numbers. For example:</p>

<pre>    print asin(2), &quot;\n&quot;;
</pre>
<p>should produce something like this (take or leave few last decimals):</p>

<pre>    1.5707963267949-1.31695789692482i
</pre>
<p>That is, a complex number with the real part of approximately 1.571 and the imaginary part of approximately -1.317.</p> <h2>PLANE ANGLE CONVERSIONS</h2>
<p>(Plane, 2-dimensional) angles may be converted with the following functions.</p>
<dl> 
<dt>deg2rad</dt> 
<dd> <pre>    $radians  = deg2rad($degrees);
    </pre> </dd> 
<dt>grad2rad</dt> 
<dd> <pre>    $radians  = grad2rad($gradians);
    </pre> </dd> 
<dt>rad2deg</dt> 
<dd> <pre>    $degrees  = rad2deg($radians);
    </pre> </dd> 
<dt>grad2deg</dt> 
<dd> <pre>    $degrees  = grad2deg($gradians);
    </pre> </dd> 
<dt>deg2grad</dt> 
<dd> <pre>    $gradians = deg2grad($degrees);
    </pre> </dd> 
<dt>rad2grad</dt> 
<dd> <pre>    $gradians = rad2grad($radians);
    </pre> </dd>
</dl>
<p>The full circle is 2 <i>pi</i> radians or <i>360</i> degrees or <i>400</i> gradians. The result is by default wrapped to be inside the [0, {2pi,360,400}) circle. If you don't want this, supply a true second argument:</p>

<pre>    $zillions_of_radians  = deg2rad($zillions_of_degrees, 1);
    $negative_degrees     = rad2deg($negative_radians, 1);
</pre>
<p>You can also do the wrapping explicitly by <b>rad2rad()</b>, <b>deg2deg()</b>, and <b>grad2grad()</b>.</p>
<dl> 
<dt>rad2rad</dt> 
<dd> <pre>    $radians_wrapped_by_2pi = rad2rad($radians);
    </pre> </dd> 
<dt>deg2deg</dt> 
<dd> <pre>    $degrees_wrapped_by_360 = deg2deg($degrees);
    </pre> </dd> 
<dt>grad2grad</dt> 
<dd> <pre>    $gradians_wrapped_by_400 = grad2grad($gradians);
    </pre> </dd>
</dl> <h2>RADIAL COORDINATE CONVERSIONS</h2>
<p><b>Radial coordinate systems</b> are the <b>spherical</b> and the <b>cylindrical</b> systems, explained shortly in more detail.</p>
<p>You can import radial coordinate conversion functions by using the &quot;:radial&quot; tag:</p>

<pre>    use Math::Trig ':radial';
    ($rho, $theta, $z)     = cartesian_to_cylindrical($x, $y, $z);
    ($rho, $theta, $phi)   = cartesian_to_spherical($x, $y, $z);
    ($x, $y, $z)           = cylindrical_to_cartesian($rho, $theta, $z);
    ($rho_s, $theta, $phi) = cylindrical_to_spherical($rho_c, $theta, $z);
    ($x, $y, $z)           = spherical_to_cartesian($rho, $theta, $phi);
    ($rho_c, $theta, $z)   = spherical_to_cylindrical($rho_s, $theta, $phi);
</pre>
<p><b>All angles are in radians</b>.</p> <h3>COORDINATE SYSTEMS</h3>
<p><b>Cartesian</b> coordinates are the usual rectangular <i>(x, y, z)</i>-coordinates.</p>
<p>Spherical coordinates, <i>(rho, theta, phi)</i>, are three-dimensional coordinates which define a point in three-dimensional space. They are based on a sphere surface. The radius of the sphere is <b>rho</b>, also known as the <i>radial</i> coordinate. The angle in the <i>xy</i>-plane (around the <i>z</i>-axis) is <b>theta</b>, also known as the <i>azimuthal</i> coordinate. The angle from the <i>z</i>-axis is <b>phi</b>, also known as the <i>polar</i> coordinate. The North Pole is therefore <i>rho, 0, 0</i>, and the Gulf of Guinea (think of the missing big chunk of Africa) <i>rho,</i> <i>0, pi/2</i>. In geographical terms <i>phi</i> is latitude (northward positive, southward negative) and <i>theta</i> is longitude (eastward positive, westward negative).</p>
<p><b>BEWARE</b>: some texts define <i>theta</i> and <i>phi</i> the other way round, some texts define the <i>phi</i> to start from the horizontal plane, some texts use <i>r</i> in place of <i>rho</i>.</p>
<p>Cylindrical coordinates, <i>(rho, theta, z)</i>, are three-dimensional coordinates which define a point in three-dimensional space. They are based on a cylinder surface. The radius of the cylinder is <b>rho</b>, also known as the <i>radial</i> coordinate. The angle in the <i>xy</i>-plane (around the <i>z</i>-axis) is <b>theta</b>, also known as the <i>azimuthal</i> coordinate. The third coordinate is the <i>z</i>, pointing up from the <b>theta</b>-plane.</p> <h3>3-D ANGLE CONVERSIONS</h3>
<p>Conversions to and from spherical and cylindrical coordinates are available. Please notice that the conversions are not necessarily reversible because of the equalities like <i>pi</i> angles being equal to <i>-pi</i> angles.</p>
<dl> 
<dt>cartesian_to_cylindrical</dt> 
<dd> <pre>    ($rho, $theta, $z) = cartesian_to_cylindrical($x, $y, $z);
    </pre> </dd> 
<dt>cartesian_to_spherical</dt> 
<dd> <pre>    ($rho, $theta, $phi) = cartesian_to_spherical($x, $y, $z);
    </pre> </dd> 
<dt>cylindrical_to_cartesian</dt> 
<dd> <pre>    ($x, $y, $z) = cylindrical_to_cartesian($rho, $theta, $z);
    </pre> </dd> 
<dt>cylindrical_to_spherical</dt> 
<dd> <pre>    ($rho_s, $theta, $phi) = cylindrical_to_spherical($rho_c, $theta, $z);
    </pre> <p>Notice that when $z is not 0 $rho_s is not equal to $rho_c.</p> </dd> 
<dt>spherical_to_cartesian</dt> 
<dd> <pre>    ($x, $y, $z) = spherical_to_cartesian($rho, $theta, $phi);
    </pre> </dd> 
<dt>spherical_to_cylindrical</dt> 
<dd> <pre>    ($rho_c, $theta, $z) = spherical_to_cylindrical($rho_s, $theta, $phi);
    </pre> <p>Notice that when $z is not 0 $rho_c is not equal to $rho_s.</p> </dd>
</dl> <h2>GREAT CIRCLE DISTANCES AND DIRECTIONS</h2>
<p>A great circle is section of a circle that contains the circle diameter: the shortest distance between two (non-antipodal) points on the spherical surface goes along the great circle connecting those two points.</p> <h3>great_circle_distance</h3>
<p>Returns the great circle distance between two points on a sphere.</p>

<pre>    $distance = great_circle_distance($theta0, $phi0, $theta1, $phi1, [, $rho]);
</pre>
<p>Where ($theta0, $phi0) and ($theta1, $phi1) are the spherical coordinates of the two points, respectively. The distance is in $rho units. The $rho is optional. It defaults to 1 (the unit sphere).</p>
<p>If you are using geographic coordinates, latitude and longitude, you need to adjust for the fact that latitude is zero at the equator increasing towards the north and decreasing towards the south. Assuming ($lat0, $lon0) and ($lat1, $lon1) are the geographic coordinates in radians of the two points, the distance can be computed with</p>

<pre>  $distance = great_circle_distance($lon0, pi/2 - $lat0,
                                    $lon1, pi/2 - $lat1, $rho);
</pre> <h3>great_circle_direction</h3>
<p>The direction you must follow the great circle (also known as <i>bearing</i>) can be computed by the <b>great_circle_direction()</b> function:</p>

<pre>  use Math::Trig 'great_circle_direction';
  $direction = great_circle_direction($theta0, $phi0, $theta1, $phi1);
</pre> <h3>great_circle_bearing</h3>
<p>Alias 'great_circle_bearing' for 'great_circle_direction' is also available.</p>

<pre>  use Math::Trig 'great_circle_bearing';
  $direction = great_circle_bearing($theta0, $phi0, $theta1, $phi1);
</pre>
<p>The result of great_circle_direction is in radians, zero indicating straight north, pi or -pi straight south, pi/2 straight west, and -pi/2 straight east.</p> <h3>great_circle_destination</h3>
<p>You can inversely compute the destination if you know the starting point, direction, and distance:</p>

<pre>  use Math::Trig 'great_circle_destination';
  # $diro is the original direction,
  # for example from great_circle_bearing().
  # $distance is the angular distance in radians,
  # for example from great_circle_distance().
  # $thetad and $phid are the destination coordinates,
  # $dird is the final direction at the destination.
  ($thetad, $phid, $dird) =
    great_circle_destination($theta, $phi, $diro, $distance);
</pre>
<p>or the midpoint if you know the end points:</p> <h3>great_circle_midpoint</h3>
<pre>  use Math::Trig 'great_circle_midpoint';
  ($thetam, $phim) =
    great_circle_midpoint($theta0, $phi0, $theta1, $phi1);
</pre>
<p>The <b>great_circle_midpoint()</b> is just a special case (with $way = 0.5) of</p> <h3>great_circle_waypoint</h3>
<pre>  use Math::Trig 'great_circle_waypoint';
  ($thetai, $phii) =
    great_circle_waypoint($theta0, $phi0, $theta1, $phi1, $way);
</pre>
<p>Where $way indicates the position of the waypoint along the great circle arc through the starting point ($theta0, $phi0) and the end point ($theta1, $phi1) relative to the distance from the starting point to the end point. So $way = 0 gives the starting point, $way = 1 gives the end point, $way &lt; 0 gives a point &quot;behind&quot; the starting point, and $way &gt; 1 gives a point beyond the end point. $way defaults to 0.5 if not given.</p>
<p>Note that antipodal points (where their distance is <i>pi</i> radians) do not have unique waypoints between them, and therefore &quot;undef&quot; is returned in such cases. If the points are the same, so the distance between them is zero, all waypoints are identical to the starting/end point.</p>
<p>The thetas, phis, direction, and distance in the above are all in radians.</p>
<p>You can import all the great circle formulas by</p>

<pre>  use Math::Trig ':great_circle';
</pre>
<p>Notice that the resulting directions might be somewhat surprising if you are looking at a flat worldmap: in such map projections the great circles quite often do not look like the shortest routes -- but for example the shortest possible routes from Europe or North America to Asia do often cross the polar regions. (The common Mercator projection does <b>not</b> show great circles as straight lines: straight lines in the Mercator projection are lines of constant bearing.)</p> <h2>EXAMPLES</h2>
<p>To calculate the distance between London (51.3N 0.5W) and Tokyo (35.7N 139.8E) in kilometers:</p>

<pre>    use Math::Trig qw(great_circle_distance deg2rad);
    # Notice the 90 - latitude: phi zero is at the North Pole.
    sub NESW { deg2rad($_[0]), deg2rad(90 - $_[1]) }
    my @L = NESW( -0.5, 51.3);
    my @T = NESW(139.8, 35.7);
    my $km = great_circle_distance(@L, @T, 6378); # About 9600 km.
</pre>
<p>The direction you would have to go from London to Tokyo (in radians, straight north being zero, straight east being pi/2).</p>

<pre>    use Math::Trig qw(great_circle_direction);
    my $rad = great_circle_direction(@L, @T); # About 0.547 or 0.174 pi.
</pre>
<p>The midpoint between London and Tokyo being</p>

<pre>    use Math::Trig qw(great_circle_midpoint rad2deg);
    my @M = great_circle_midpoint(@L, @T);
    sub SWNE { rad2deg( $_[0] ), 90 - rad2deg( $_[1] ) }
    my @lonlat = SWNE(@M);
</pre>
<p>or about 69 N 89 E, on the Putorana Plateau of Siberia.</p>
<p><b>NOTE</b>: you <b>cannot</b> get from A to B like this:</p>

<pre>   Dist = great_circle_distance(A, B)
   Dir  = great_circle_direction(A, B)
   C    = great_circle_destination(A, Dist, Dir)
</pre>
<p>and expect C to be B, because the bearing constantly changes when going from A to B (except in some special case like the meridians or the circles of latitudes) and in <b>great_circle_destination()</b> one gives a <b>constant</b> bearing to follow.</p> <h3>CAVEAT FOR GREAT CIRCLE FORMULAS</h3>
<p>The answers may be off by few percentages because of the irregular (slightly aspherical) form of the Earth. The errors are at worst about 0.55%, but generally below 0.3%.</p> <h3>Real-valued asin and acos</h3>
<p>For small inputs <b>asin()</b> and <b>acos()</b> may return complex numbers even when real numbers would be enough and correct, this happens because of floating-point inaccuracies. You can see these inaccuracies for example by trying theses:</p>

<pre>  print cos(1e-6)**2+sin(1e-6)**2 - 1,&quot;\n&quot;;
  printf &quot;%.20f&quot;, cos(1e-6)**2+sin(1e-6)**2,&quot;\n&quot;;
</pre>
<p>which will print something like this</p>

<pre>  -1.11022302462516e-16
  0.99999999999999988898
</pre>
<p>even though the expected results are of course exactly zero and one. The formulas used to compute <b>asin()</b> and <b>acos()</b> are quite sensitive to this, and therefore they might accidentally slip into the complex plane even when they should not. To counter this there are two interfaces that are guaranteed to return a real-valued output.</p>
<dl> 
<dt>asin_real</dt> 
<dd> <pre>    use Math::Trig qw(asin_real);
    $real_angle = asin_real($input_sin);
    </pre> <p>Return a real-valued arcus sine if the input is between [-1, 1], <b>inclusive</b> the endpoints. For inputs greater than one, pi/2 is returned. For inputs less than minus one, -pi/2 is returned.</p> </dd> 
<dt>acos_real</dt> 
<dd> <pre>    use Math::Trig qw(acos_real);
    $real_angle = acos_real($input_cos);
    </pre> <p>Return a real-valued arcus cosine if the input is between [-1, 1], <b>inclusive</b> the endpoints. For inputs greater than one, zero is returned. For inputs less than minus one, pi is returned.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Saying &quot;use Math::Trig;&quot; exports many mathematical routines in the caller environment and even overrides some (&quot;sin&quot;, &quot;cos&quot;). This is construed as a feature by the Authors, actually... ;-)</p>
<p>The code is not optimized for speed, especially because we use &quot;Math::Complex&quot; and thus go quite near complex numbers while doing the computations even when the arguments are not. This, however, cannot be completely avoided if we want things like asin(2) to give an answer instead of giving a fatal runtime error.</p>
<p>Do not attempt navigation using these formulas.</p> <h2>SEE ALSO</h2>
<p>Math::Complex</p> <h2>AUTHORS</h2>
<p>Jarkko Hietaniemi &lt;<i>jhi!at!iki.fi</i>&gt;, Raphael Manfredi &lt;<i>Raphael_Manfredi!at!pobox.com</i>&gt;, Zefram &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
