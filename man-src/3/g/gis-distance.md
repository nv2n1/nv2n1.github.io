---
title: "GIS::Distance(3)"
name: "gis-distance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance/"
description: "GIS::Distance – Calculate geographic distances."
---

<p>GIS::Distance – Calculate geographic distances.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GIS::Distance;
    
    # Use the GIS::Distance::Haversine formula by default.
    my $gis = GIS::Distance-&gt;new();
    
    # Or choose a different formula.
    my $gis = GIS::Distance-&gt;new( 'Polar' );
    
    # Returns a Class::Measure object.
    my $distance = $gis-&gt;distance( $lat1, $lon1, $lat2, $lon2 );
    
    print $distance-&gt;meters();</code></pre><h2>DESCRIPTION</h2>
<p>This module calculates distances between geographic points on, at the moment, planet Earth. Various &quot;FORMULAS&quot; are available that provide different levels of accuracy versus speed.</p>
<p>GIS::Distance::Fast, a separate distribution, ships with C implementations of some of the formulas shipped with GIS::Distance. If you're looking for speed then install it and the ::Fast formulas will be automatically used by this module.</p> <h2>METHODS</h2> <h3>distance</h3>
<pre>    my $distance = $gis-&gt;distance( $lat1, $lon1, $lat2, $lon2 );
    
    my $point1 = Geo::Point-&gt;latlong( $lat1, $lon1 );
    my $point2 = Geo::Point-&gt;latlong( $lat2, $lon2 );
    my $distance = $gis-&gt;distance( $point1, $point2 );
</pre>
<p>Takes either two decimal latitude and longitude pairs, or two Geo::Point objects.</p>
<p>Returns a Class::Measure::Length object for the distance between the two degree lats/lons.</p>
<p>See &quot;distance_metal&quot; for a faster, but less feature rich, method.</p> <h3>distance_metal</h3>
<p>This works just like &quot;distance&quot; except for:</p>
<ul> <li>Does not accept Geo::Point objects. Only decimal latitude and longitude pairs.</li> <li>Does not return a Class::Measure object. Instead kilometers are always returned.</li> <li>Does no argument checking.</li> <li>Does not support formula arguments which are supported by at least the GIS::Distance::GeoEllipsoid formula.</li>
</ul>
<p>Calling this gets you pretty close to the fastest bare metal speed you can get. The speed improvements of calling this is noticeable over hundreds of thousands of iterations only and you've got to decide if its worth the safety and features you are dropping. Read more in the &quot;SPEED&quot; section.</p> <h2>ARGUMENTS</h2>
<pre>    my $gis = GIS::Distance-&gt;new( $formula );
</pre>
<p>When you call &quot;new()&quot; you may pass a partial or full formula class name as the first argument. The default is &quot;Haversive&quot;.</p>
<p>If you pass a partial name, as in:</p>

<pre>    my $gis = GIS::Distance-&gt;new( 'Haversine' );
</pre>
<p>Then the following modules will be looked for in order:</p>

<pre>    GIS::Distance::Fast::Haversine
    GIS::Distance::Haversine
    Haversine
</pre>
<p>Install GIS::Distance::Fast to get access to the &quot;Fast::&quot; (XS) implementations of the formula classes.</p>
<p>You may globally disable the automatic use of the &quot;Fast::&quot; formulas by setting the &quot;GIS_DISTANCE_PP&quot; environment variable. Although, its likely simpler to just provide a full class name to get the same effect:</p>

<pre>    my $gis = GIS::Distance-&gt;new( 'GIS::Distance::Haversine' );
</pre> <h2>SPEED</h2>
<p>Not that this module is slow, but if you're doing millions of distance calculations a second you may find that adjusting your code a bit may make it faster. Here are some options.</p>
<p>Install GIS::Distance::Fast to get the XS variants for most of the PP formulas.</p>
<p>Use &quot;distance_metal&quot; instead of &quot;distance&quot;.</p>
<p>Call the undocumented &quot;_distance()&quot; function that each formula class has. For example you could bypass this module entirely and just do:</p>

<pre>    use GIS::Distance::Fast::Haversine;
    my $km = GIS::Distance::Fast::Haversine::_distance( @coords );
</pre>
<p>The above would be the ultimate speed demon (as shown in benchmarking) but throws away some flexibility and adds some foot-gun support.</p>
<p>Here's a benchmarks for these options:</p>

<pre>    2019-03-13T09:34:00Z
    GIS::Distance 0.15
    GIS::Distance::Fast 0.12
    GIS::Distance::Fast::Haversine 0.12
    GIS::Distance::Haversine 0.15
                                                                 Rate
    PP Haversine - GIS::Distance-&gt;distance                   123213/s
    XS Haversine - GIS::Distance-&gt;distance                   196232/s
    PP Haversine - GIS::Distance-&gt;distance_metal             356379/s
    PP Haversine - GIS::Distance::Haversine::_distance       385208/s
    XS Haversine - GIS::Distance-&gt;distance_metal             3205128/s
    XS Haversine - GIS::Distance::Fast::Haversine::_distance 8620690/s
</pre>
<p>You can run your own benchmarks using the included &quot;author/bench&quot; script. The above results were produced with:</p>

<pre>    author/bench -f Haversine
</pre>
<p>The slowest result was about &quot;125000/s&quot;, or about &quot;8ms&quot; each call. This could be a substantial burden in some contexts, such as live HTTP responses to human users and running large batch jobs, to name just two.</p>
<p>In conclusion, if you can justify the speed gain, switching to &quot;distance_metal&quot; and installing GIS::Distance::Fast looks to be an ideal setup.</p>
<p>As always with performance and benchmarking, YMMV.</p> <h2>COORDINATES</h2>
<p>When passing latitudinal and longitudinal coordinates to &quot;distance&quot; they must always be in decimal degree format. Here is some sample code for converting from other formats to decimal:</p>

<pre>    # DMS to Decimal
    my $decimal = $degrees + ($minutes/60) + ($seconds/3600);
    
    # Precision Six Integer to Decimal
    my $decimal = $integer * .000001;
</pre>
<p>If you want to convert from decimal radians to degrees you can use Math::Trig's rad2deg function.</p> <h2>FORMULAS</h2>
<p>These formulas come bundled with this distribution:</p>
<ul> <li>GIS::Distance::ALT</li> <li>GIS::Distance::Cosine</li> <li>GIS::Distance::GreatCircle</li> <li>GIS::Distance::Haversine</li> <li>GIS::Distance::MathTrig</li> <li>GIS::Distance::Null</li> <li>GIS::Distance::Polar</li> <li>GIS::Distance::Vincenty</li>
</ul>
<p>These formulas are available on CPAN:</p>
<ul> <li>&quot;FORMULAS&quot; in GIS::Distance::Fast</li> <li>GIS::Distance::GeoEllipsoid</li>
</ul> <h2>AUTHORING</h2>
<p>Take a look at GIS::Distance::Formula for instructions on authoring new formula classes.</p> <h2>SEE ALSO</h2>
<ul> <li>Geo::Distance - Is deprecated in favor of using this module.</li> <li>Geo::Distance::Google - While in the Geo::Distance namespace, this isn't actually related to Geo::Distance at all. Might be useful though.</li> <li>GIS::Distance::Lite - An old fork of this module, not recommended.</li> <li>Geo::Distance::XS - Used to be used by Geo::Distance but no longer is.</li> <li>Geo::Ellipsoid - Or use GIS::Distance::GeoEllipsoid for a uniform interface.</li> <li>Geo::Inverse - Does some distance calculations, but seems less than useful as all the code looks to be taken from Geo::Ellipsoid.</li>
</ul> <h2>SUPPORT</h2>
<p>Please submit bugs and feature requests to the GIS-Distance GitHub issue tracker:</p>
<p>&lt;https://github.com/bluefeet/GIS-Distance/issues&gt;</p> <h2>AUTHOR</h2>
<pre>    Aran Clary Deltac &lt;bluefeet@gmail.com&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre>    Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;
    Florian Schlichting &lt;fsfs@debian.org&gt;
</pre> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
