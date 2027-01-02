---
title: "Geo::Coordinates::UTM(3)"
name: "geo-coordinates-utm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-utm/"
description: "Geo::Coordinates::UTM – Perl extension for Latitiude Longitude conversions."
---

<p>Geo::Coordinates::UTM – Perl extension for Latitiude Longitude conversions.</p> <h2>SYNOPSIS</h2>
<pre><code>use Geo::Coordinates::UTM;
my ($zone,$easting,$northing)=latlon_to_utm($ellipsoid,$latitude,$longitude);
my ($latitude,$longitude)=utm_to_latlon($ellipsoid,$zone,$easting,$northing);
my ($zone,$easting,$northing)=mgrs_to_utm($mgrs);
my ($latitude,$longitude)=mgrs_to_latlon($ellipsoid,$mgrs);
my ($mgrs)=utm_to_mgrs($zone,$easting,$northing);
my ($mgrs)=latlon_to_mgrs($ellipsoid,$latitude,$longitude);
my @ellipsoids=ellipsoid_names;
my($name, $r, $sqecc) = ellipsoid_info 'WGS-84';</code></pre><h2>DESCRIPTION</h2>
<p>This module will translate latitude longitude coordinates to Universal Transverse Mercator(UTM) coordinates and vice versa.</p> <h3>Mercator Projection</h3>
<p>The Mercator projection was first invented to help mariners. They needed to be able to take a course and know the distance traveled, and draw a line on the map which showed the day's journey. In order to do this, Mercator invented a projection which preserved length, by projecting the earth's surface onto a cylinder, sharing the same axis as the earth itself. This caused all Latitude and Longitude lines to intersect at a 90 degree angle, thereby negating the problem that longitude lines get closer together at the poles.</p> <h3>Transverse Mercator Projection</h3>
<p>A Transverse Mercator projection takes the cylinder and turns it on its side. Now the cylinder's axis passes through the equator, and it can be rotated to line up with the area of interest. Many countries use Transverse Mercator for their grid systems.</p> <h3>Universal Transverse Mercator</h3>
<p>The Universal Transverse Mercator(UTM) system sets up a universal world wide system for mapping. The Transverse Mercator projection is used, with the cylinder in 60 positions. This creates 60 zones around the world. Positions are measured using Eastings and Northings, measured in meters, instead of Latitude and Longitude. Eastings start at 500,000 on the centre line of each zone. In the Northern Hemisphere, Northings are zero at the equator and increase northward. In the Southern Hemisphere, Northings start at 10 million at the equator, and decrease southward. You must know which hemisphere and zone you are in to interpret your location globally. Distortion of scale, distance, direction and area increase away from the central meridian.</p>
<p>UTM projection is used to define horizontal positions world-wide by dividing the surface of the Earth into 6 degree zones, each mapped by the Transverse Mercator projection with a central meridian in the center of the zone. UTM zone numbers designate 6 degree longitudinal strips extending from 80 degrees South latitude to 84 degrees North latitude. UTM zone characters designate 8 degree zones extending north and south from the equator. Eastings are measured from the central meridian (with a 500 km false easting to insure positive coordinates). Northings are measured from the equator (with a 10,000 km false northing for positions south of the equator).</p>
<p>UTM is applied separately to the Northern and Southern Hemisphere, thus within a single UTM zone, a single X / Y pair of values will occur in both the Northern and Southern Hemisphere. To eliminate this confusion, and to speed location of points, a UTM zone is sometimes subdivided into 20 zones of Latitude. These grids can be further subdivided into 100,000 meter grid squares with double-letter designations. This subdivision by Latitude and further division into grid squares is generally referred to as the Military Grid Reference System (MGRS). The unit of measurement of UTM is always meters and the zones are numbered from 1 to 60 eastward, beginning at the 180th meridian. The scale distortion in a north-south direction parallel to the central meridian (CM) is constant However, the scale distortion increases either direction away from the CM. To equalize the distortion of the map across the UTM zone, a scale factor of 0.9996 is applied to all distance measurements within the zone. The distortion at the zone boundary, 3 degrees away from the CM is approximately 1%.</p> <h3>Datums and Ellipsoids</h3>
<p>Unlike local surveys, which treat the Earth as a plane, the precise determination of the latitude and longitude of points over a broad area must take into account the actual shape of the Earth. To achieve the precision necessary for accurate location, the Earth cannot be assumed to be a sphere. Rather, the Earth's shape more closely approximates an ellipsoid (oblate spheroid): flattened at the poles and bulging at the Equator. Thus the Earth's shape, when cut through its polar axis, approximates an ellipse. A &quot;Datum&quot; is a standard representation of shape and offset for coordinates, which includes an ellipsoid and an origin. You must consider the Datum when working with geospatial data, since data with two different Datum will not line up. The difference can be as much as a kilometer!</p> <h2>EXAMPLES</h2>
<p>A description of the available ellipsoids and sample usage of the conversion routines follows</p> <h3>Ellipsoids</h3>
<p>The Ellipsoids available are as follows:</p>
<dl> 
<dt>1 Airy</dt> 
 
<dt>2 Australian National</dt> 
 
<dt>3 Bessel 1841</dt> 
 
<dt>4 Bessel 1841 (Nambia)</dt> 
 
<dt>5 Clarke 1866</dt> 
 
<dt>6 Clarke 1880</dt> 
 
<dt>7 Everest 1830 (India)</dt> 
 
<dt>8 Fischer 1960 (Mercury)</dt> 
 
<dt>9 Fischer 1968</dt> 
 
<dt>10 GRS 1967</dt> 
 
<dt>11 GRS 1980</dt> 
 
<dt>12 Helmert 1906</dt> 
 
<dt>13 Hough</dt> 
 
<dt>14 International</dt> 
 
<dt>15 Krassovsky</dt> 
 
<dt>16 Modified Airy</dt> 
 
<dt>17 Modified Everest</dt> 
 
<dt>18 Modified Fischer 1960</dt> 
 
<dt>19 South American 1969</dt> 
 
<dt>20 WGS 60</dt> 
 
<dt>21 WGS 66</dt> 
 
<dt>22 WGS-72</dt> 
 
<dt>23 WGS-84</dt> 
 
<dt>24 Everest 1830 (Malaysia)</dt> 
 
<dt>25 Everest 1956 (India)</dt> 
 
<dt>26 Everest 1964 (Malaysia and Singapore)</dt> 
 
<dt>27 Everest 1969 (Malaysia)</dt> 
 
<dt>28 Everest (Pakistan)</dt> 
 
<dt>29 Indonesian 1974</dt> 
 
<dt>30 Arc 1950</dt> 
 
<dt>30 NAD 27</dt> 
 
<dt>30 NAD 83</dt> 

</dl> <h3>ellipsoid_names</h3>
<p>The ellipsoids can be accessed using ellipsoid_names. To store thes into an array you could use</p>

<pre>     my @names = ellipsoid_names;
</pre> <h3>ellipsoid_info</h3>
<p>Ellipsoids may be called either by name, or number. To return the ellipsoid information, ( &quot;official&quot; name, equator radius and square eccentricity) you can use ellipsoid_info and specify a name. The specified name can be numeric (for compatibility reasons) or a more-or-less exact name. Any text between parentheses will be ignored.</p>

<pre>     my($name, $r, $sqecc) = ellipsoid_info 'wgs84';
     my($name, $r, $sqecc) = ellipsoid_info 'WGS 84';
     my($name, $r, $sqecc) = ellipsoid_info 'WGS-84';
     my($name, $r, $sqecc) = ellipsoid_info 'WGS-84 (new specs)';
     my($name, $r, $sqecc) = ellipsoid_info 23;
</pre> <h3>latlon_to_utm</h3>
<p>Latitude values in the southern hemisphere should be supplied as negative values (e.g. 30 deg South will be -30). Similarly Longitude values West of the meridian should also be supplied as negative values. Both latitude and longitude should not be entered as deg,min,sec but as their decimal equivalent, e.g. 30 deg 12 min 22.432 sec should be entered as 30.2062311</p>
<p>The ellipsoid value should correspond to one of the numbers above, e.g. to use WGS-84, the ellipsoid value should be 23</p>
<p>For latitude 57deg 49min 59.000sec North <br/> longitude 02deg 47min 20.226sec West</p>
<p>using Clarke 1866 (Ellipsoid 5)</p>

<pre>     ($zone,$east,$north)=latlon_to_utm('clarke 1866',57.803055556,-2.788951667)
</pre>
<p>returns</p>

<pre>     $zone  = 30V
     $east  = 512543.777159849
     $north = 6406592.20049111
</pre> <h3>latlon_to_utm_force_zone</h3>
<p>On occasions, it is necessary to map a pair of (latitude, longitude) coordinates to a predefined zone. This function allows to select the projection zone as follows:</p>

<pre>     ($zone, $east, $north)=latlon_to_utm('international', $zone_number,
                                          $latitude, $longitude)
</pre>
<p>For instance, Spain territory goes over zones 29, 30 and 31 but sometimes it is convenient to use the projection corresponding to zone 30 for all the country.</p>
<p>Santiago de Compostela is at 42deg 52min 57.06sec North, 8deg 32min 28.70sec West</p>

<pre>    ($zone, $east, $norh)=latlon_to_utm('international',  42.882517, -8.541306)
</pre>
<p>returns</p>

<pre>     $zone = 29T
     $east = 537460.331
     $north = 4747955.991
</pre>
<p>but forcing the conversion to zone 30:</p>

<pre>    ($zone, $east, $norh)=latlon_to_utm_force_zone('international',
                                                   30, 42.882517, -8.541306)
</pre>
<p>returns</p>

<pre>    $zone = 30T
    $east = 47404.442
    $north = 4762771.704
</pre> <h3>utm_to_latlon</h3>
<p>Reversing the above example,</p>

<pre>     ($latitude,$longitude)=utm_to_latlon(5,'30V',512543.777159849,6406592.20049111)
</pre>
<p>returns</p>

<pre>     $latitude  = 57.8030555601332
     $longitude = -2.7889516669741
     which equates to
     latitude  57deg 49min 59.000sec North
     longitude 02deg 47min 20.226sec West
</pre> <h3>latlon_to_mgrs</h3>
<p>Latitude values in the southern hemisphere should be supplied as negative values (e.g. 30 deg South will be -30). Similarly Longitude values West of the meridian should also be supplied as negative values. Both latitude and longitude should not be entered as deg,min,sec but as their decimal equivalent, e.g. 30 deg 12 min 22.432 sec should be entered as 30.2062311</p>
<p>The ellipsoid value should correspond to one of the numbers above, e.g. to use WGS-84, the ellipsoid value should be 23</p>
<p>For latitude 57deg 49min 59.000sec North <br/> longitude 02deg 47min 20.226sec West</p>
<p>using WGS84 (Ellipsoid 23)</p>

<pre>     ($mgrs)=latlon_to_mgrs(23,57.8030590197684,-2.788956799)
</pre>
<p>returns</p>

<pre>     $mgrs  = 30VWK1254306804
</pre> <h3>mgrs_to_latlon</h3>
<p>Reversing the above example,</p>

<pre>     ($latitude,$longitude)=mgrs_to_latlon(23,'30VWK1254306804')
</pre>
<p>returns</p>

<pre>     $latitude  = 57.8030590197684
     $longitude = -2.788956799645
</pre> <h3>mgrs_to_utm</h3>
<pre>    Similarly it is possible to convert MGRS directly to UTM
        ($zone,$easting,$northing)=mgrs_to_utm('30VWK1254306804')
    returns
        $zone = 30V
        $easting = 512543
        $northing = 6406804
</pre> <h3>utm_to_mgrs</h3>
<pre>    and the inverse converting from UTM yo MGRS is done as follows
       ($mgrs)=utm_to_mgrs('30V',512543,6406804);
    returns
        $mgrs = 30VWK1254306804
</pre> <h2>AUTHOR</h2>
<p>Graham Crookham, grahamc@cpan.org</p> <h2>THANKS</h2>
<p>Thanks go to the following:</p>
<p>Felipe Mendonca Pimenta for helping out with the Southern hemisphere testing.</p>
<p>Michael Slater for discovering the Escape \Q bug.</p>
<p>Mark Overmeer for the ellipsoid_info routines and code review.</p>
<p>Lok Yan for the &gt;72deg. N bug.</p>
<p>Salvador Fandino for the forced zone UTM and additional tests</p>
<p>Matthias Lendholt for modifications to MGRS calculations</p>
<p>Peder Stray for the short MGRS patch</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000,2002,2004,2007,2010,2013 by Graham Crookham. All rights reserved.</p>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
