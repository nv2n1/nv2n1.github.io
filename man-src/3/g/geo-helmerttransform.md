---
title: "Geo::HelmertTransform(3)"
name: "geo-helmerttransform"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-helmerttransform/"
description: "Geo::HelmertTransform – perform \"Helmert\" transformations between coordinates"
---

<p>Geo::HelmertTransform – perform &quot;Helmert&quot; transformations between coordinates</p> <h2>VERSION</h2>
<p>1.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Geo::HelmertTransform;
    my ($lat, $lon, $h) = ...; # from OS map
    my $airy1830 = Geo::HelmertTransform::datum('Airy1830');
    my $wgs84 = Geo::HelmertTransform::datum('WGS84');
    ($lat, $lon, $h)
        = Geo::HelmertTransform::convert_datum($airy1830, $wgs84,
                                                $lat, $lon, $h);</code></pre><h2>DESCRIPTION</h2>
<p>Perform transformations between geographical coordinates in different datums.</p>
<p>It is usual to describe geographical points in terms of their polar coordinates (latitude, longitude and altitude) referenced to a &quot;datum ellipsoid&quot;, which is used to approximate the Earth's geoid. The latitude, longitude and altitude of a given physical point vary depending on which datum ellipsoid is in use. Unfortunately, a number of ellipsoids are in everyday use, and so it is often necessary to transform geographical coordinates between different datum ellipsoids.</p>
<p>Two different datum ellipsoids may differ in the locations of their centers, or in their shape; and there may be an angle between their equatorial planes or the meridians relative to which longitude is measured. The Helmert Transform, which this module implements, is a linear transformation of coordinates between pairs of datum ellipsoids in the limit of small angles of deviation between them.</p> <h2>CONVENTIONS</h2>
<p>Latitude is expressed in degrees, positive-north; longitude in degrees, positive-east. Heights (ellipsoid) and cartesian coordinates are in meters.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>rad_to_deg RADIANS</dt> 
<dd>Convert RADIANS to degrees.</dd> 
<dt>deg_to_rad DEGREES</dt> 
<dd>Convert DEGREES to radians.</dd> 
<dt>geo_to_xyz DATUM LAT LON H</dt> 
<dd>Return the Cartesian (X, Y, Z) coordinates for the geographical coordinates (LAT, LON, H) in the given DATUM.</dd> 
<dt>xyz_to_geo DATUM X Y Z</dt> 
<dd>Return the geographical (LAT, LON, H) coordinates for the Cartesian coordinates (X, Y, Z) in the given DATUM. This is an iterative procedure.</dd> 
<dt>convert_datum D1 D2 LAT LON H</dt> 
<dd>Given geographical coordinates (LAT, LON, H) in datum D1, return the corresponding coordinates in datum D2. This assumes that the transformations are small, and always converts via WGS84.</dd> 
<dt>datum NAME</dt> 
<dd>Return the datum of the given NAME. Currently implemented are:</dd>
</dl> <dl> 
<dt>Airy1830</dt> 
<dd>The 1830 Airy ellipsoid to which the British Ordnance Survey's National Grid is referenced.</dd> 
<dt>Airy1830Modified</dt> 
<dd>The modified 1830 Airy ellipsoid to which the Irish Grid (as used by Ordnance Survey Ireland and Ordnance Survey Northern Ireland); also known as the Ireland 1975 datum.</dd> 
<dt>WGS84</dt> 
<dd>The global datum used for GPS.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><i>A guide to coordinate systems in Great Britain</i>, http://www.gps.gov.uk/guidecontents.asp</p>
<p><i>Making maps compatible with GPS</i>, http://www.osni.gov.uk/downloads/Making%20maps%20GPS%20compatible.pdf</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Written by Chris Lightfoot, team@mysociety.org</p>
<p>Copyright (c) UK Citizens Online Democracy.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
