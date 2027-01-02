---
title: "GPS::Point(3)"
name: "gps-point"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gps-point/"
description: "GPS::Point – Provides an object interface for a GPS point."
---

<p>GPS::Point – Provides an object interface for a GPS point.</p> <h2>SYNOPSIS</h2>
<pre><code>  use GPS::Point;
  my $obj=GPS::Point-&gt;newGPSD($GPSD_O_line);#e.g. GPSD,O=....
  my $obj=GPS::Point-&gt;new(
         time        =&gt; $time,    #float seconds from the unix epoch
         lat         =&gt; $lat,     #signed degrees
         lon         =&gt; $lon,     #signed degrees
         alt         =&gt; $hae,     #meters above the WGS-84 ellipsoid
         speed       =&gt; $speed,   #meters/second (over ground)
         heading     =&gt; $heading, #degrees clockwise from North
         climb       =&gt; $climb,   #meters/second
         etime       =&gt; $etime,   #float seconds
         ehorizontal =&gt; $ehz,     #float meters
         evertical   =&gt; $evert,   #float meters
         espeed      =&gt; $espeed,  #meters/second
         eheading    =&gt; $ehead,   #degrees
         eclimb      =&gt; $eclimb,  #meters/second
         mode        =&gt; $mode,    #GPS mode [?=&gt;undef,None=&gt;1,2D=&gt;2,3D=&gt;3]
         tag         =&gt; $tag,     #Name of the GPS message for data
       );</code></pre><h2>DESCRIPTION</h2>
<p>This is a re-write of Net::GPSD::Point with the goal of being more re-usable.</p>
<p>GPS::Point - Provides an object interface for a GPS fix (e.g. Position, Velocity and Time).</p>

<pre>  Note: Please use Geo::Point, if you want 2D or projection support.
</pre> <h2>USAGE</h2>
<pre>  print scalar($point-&gt;latlon), &quot;\n&quot;;       #latlon in scalar context
  my ($x,$y,$z)=$point-&gt;ecef;               #if Geo::ECEF is available
  my $GeoPointObject=$point-&gt;GeoPoint;      #if Geo::Point is available
  my @distance=$point-&gt;distance($point2);   #if Geo::Inverse is available
  my $distance=$point-&gt;distance($point2);   #if Geo::Inverse-&gt;VERSION &gt;=0.05
</pre> <h2>USAGE TODO</h2>
<pre>  my $obj=GPS::Point-&gt;newNMEA($NMEA_lines); #e.g. GGA+GSA+RMC
</pre> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>  my $obj = GPS::Point-&gt;new();
</pre> <h3>newGPSD</h3>
<pre>  my $obj=GPS::Point-&gt;newGPSD($GPSD_O_line);#e.g. GPSD,O=....
</pre>
<p>Note: GPSD protocol 2 is soon to be defunct.</p> <h3>newMulti</h3>
<p>Constructs a GPS::Point from a Multitude of arguments. Arguments can be a GPS::Point, Geo::Point, {lat=&gt;$lat,lon=&gt;$lon} (can be blessed), [$lat, $lon] (can be blessed) or a ($lat, $lon) pair.</p>

<pre>  my $point=GPS::Point-&gt;newMulti( $lat, $lon, $alt ); #supports lat, lon and alt
  my $point=GPS::Point-&gt;newMulti([$lat, $lon, $alt]); #supports lat, lon and alt
  my $point=GPS::Point-&gt;newMulti({lat=&gt;$lat, lon=&gt;$lon, ...});
  my $point=GPS::Point-&gt;newMulti(GPS::Point-&gt;new(lat=&gt;$lat, lon=&gt;$lon));
  my $point=GPS::Point-&gt;newMulti(Geo::Point-&gt;new(lat=&gt;$lat, long=&gt;$lon, proj=&gt;'wgs84'));
  my $point=GPS::Point-&gt;newMulti({latitude=&gt;$lat, longtude=&gt;$lon});
</pre>
<p>Note: Hash reference context supports the following keys lat, lon, alt, latitude, longitude, long, altitude, elevation, hae, elev.</p>
<p>Note: Units are always decimal degrees for latitude and longitude and meters above the WGS-84 ellipsoid for altitude.</p> <h3>initialize, initializeGPSD, initializeMulti</h3> <h2>METHODS (Base)</h2> <h3>time</h3>
<p>Sets or returns seconds since the Unix epoch, UTC (float, seconds)</p>

<pre>  print $obj-&gt;time, &quot;\n&quot;;
</pre> <h3>lat, latitude</h3>
<p>Sets or returns Latitude (float, degrees)</p>

<pre>  print $obj-&gt;lat, &quot;\n&quot;;
</pre> <h3>lon, long, longitude</h3>
<p>Sets or returns Longitude (float, degrees)</p>

<pre>  print $obj-&gt;lon, &quot;\n&quot;;
</pre> <h3>alt, altitude, hae, elevation</h3>
<p>Sets or returns Altitude (float, meters)</p>

<pre>  print $obj-&gt;alt, &quot;\n&quot;;
</pre> <h3>speed</h3>
<p>Sets or returns speed (float, meters/sec)</p>

<pre>  print $obj-&gt;speed, &quot;\n&quot;;
</pre> <h3>heading, bearing</h3>
<p>Sets or returns heading (float, degrees)</p>

<pre>  print $obj-&gt;heading, &quot;\n&quot;;
</pre> <h3>climb</h3>
<p>Sets or returns vertical velocity (float, meters/sec)</p>

<pre>  print $obj-&gt;climb, &quot;\n&quot;;
</pre> <h3>etime</h3>
<p>Sets or returns estimated timestamp error (float, seconds, 95% confidence)</p>

<pre>  print $obj-&gt;etime, &quot;\n&quot;;
</pre> <h3>ehorizontal</h3>
<p>Sets or returns horizontal error estimate (float, meters)</p>

<pre>  print $obj-&gt;ehorizontal, &quot;\n&quot;;
</pre> <h3>evertical</h3>
<p>Sets or returns vertical error estimate (float, meters)</p>

<pre>  print $obj-&gt;evertical, &quot;\n&quot;;
</pre> <h3>espeed</h3>
<p>Sets or returns error estimate for speed (float, meters/sec, 95% confidence)</p>

<pre>  print $obj-&gt;espeed, &quot;\n&quot;;
</pre> <h3>eheading</h3>
<p>Sets or returns error estimate for course (float, degrees, 95% confidence)</p>

<pre>  print $obj-&gt;eheading, &quot;\n&quot;;
</pre> <h3>eclimb</h3>
<p>Sets or returns Estimated error for climb/sink (float, meters/sec, 95% confidence)</p>

<pre>  print $obj-&gt;eclimb, &quot;\n&quot;;
</pre> <h3>mode</h3>
<p>Sets or returns the NMEA mode (integer; undef=&gt;no mode value yet seen, 1=&gt;no fix, 2=&gt;2D, 3=&gt;3D)</p>

<pre>  print $obj-&gt;mode, &quot;\n&quot;;
</pre> <h3>tag</h3>
<p>Sets or returns a tag identifying the last sentence received. For NMEA devices this is just the NMEA sentence name; the talker-ID portion may be useful for distinguishing among results produced by different NMEA talkers in the same wire. (string)</p>

<pre>  print $obj-&gt;tag, &quot;\n&quot;;
</pre> <h2>METHODS (Value Added)</h2> <h3>fix</h3>
<p>Returns either 1 or 0 based upon if the GPS point is from a valid fix or not.</p>

<pre>  print $obj-&gt;fix, &quot;\n&quot;;
</pre>
<p>At a minimum this method requires mode to be set.</p> <h3>datetime</h3>
<p>Returns a DateTime object from time</p>

<pre>  my $dt=$point-&gt;datetime;
</pre>
<p>At a minimum this method requires time to be set.</p> <h3>latlon, latlong</h3>
<p>Returns Latitude, Longitude as an array in array context and as a space joined string in scalar context</p>

<pre>  my @latlon=$point-&gt;latlon;
  my $latlon=$point-&gt;latlon;
</pre>
<p>At a minimum this method requires lat and lon to be set.</p> <h3>setAltitude</h3>
<p>Sets altitude from USGS web service and then returns the GPS::Point object. This method is a wrapper around Geo::WebService::Elevation::USGS.</p>

<pre>  my $point=GPS::Point-&gt;new(lat=&gt;$lat, lon=&gt;$lon)-&gt;setAltitude;
  $point-&gt;setAltitude;
  my $alt=$point-&gt;alt;
</pre>
<p>At a minimum this method requires lat and lon to be set and alt to be undef.</p> <h3>ecef</h3>
<p>Returns ECEF coordinates. This method is a wrapper around Geo::ECEF.</p>

<pre>  my ($x,$y,$z) = $point-&gt;ecef;
  my @xyz       = $point-&gt;ecef;
  my $xyz_aref  = $point-&gt;ecef; #if Geo::ECEF-&gt;VERSION &gt;= 0.08
</pre>
<p>At a minimum this method requires lat and lon to be set. (alt of 0 is assumed by Geo::ECEF-&gt;ecef).</p> <h3>GeoPoint</h3>
<p>Returns a Geo::Point Object in the WGS-84 projection.</p>

<pre>  my $GeoPointObject = $point-&gt;GeoPoint;
</pre>
<p>At a minimum this method requires lat and lon to be set.</p> <h3>distance</h3>
<p>Returns distance in meters between the object point and the argument point. The argument can be any valid argument of newMulti constructor. This method is a wrapper around Geo::Inverse.</p>

<pre>  my ($faz, $baz, $dist) = $point-&gt;distance($pt2); #Array context
  my $dist = $point-&gt;distance($lat, $lon);  #if Geo::Inverse-&gt;VERSION &gt;=0.05
</pre>
<p>At a minimum this method requires lat and lon to be set.</p> <h3>track</h3>
<p>Returns a point object at the predicted location in time seconds assuming constant velocity. Using Geo::Forward calculation.</p>

<pre>  my $new_point=$point-&gt;track($seconds); #default $point-&gt;heading
  my $new_point=$point-&gt;track($seconds =&gt; $heading);
</pre>
<p>At a minimum this method requires lat and lon to be set. It might be very useful to have speed, heading and time set although they all default to zero.</p> <h3>forward</h3>
<p>Returns a point object at the distance and heading using Geo::Forward calculations.</p>

<pre>  my $point=$point-&gt;forward($dist);             #default $point-&gt;heading
  my $point=$point-&gt;forward($dist =&gt; $heading); #meters =&gt; degrees
</pre>
<p>At a minimum this method requires lat and lon to be set. It might be useful to have heading set although the default is zero.</p> <h3>buffer</h3>
<p>Returns a list of GPS::Point objects equidistant from the current object location.</p>

<pre>  my @buffer=$point-&gt;buffer($radius_meters, $sections); #returns (GPS::Point, GPS::Point, ...)
  my $buffer=$point-&gt;buffer($radius_meters, $sections); #returns [GPS::Point, GPS::Point, ...]
</pre> <h2>BUGS</h2>
<p>Please log on RT and send email to GPSD-DEV or GEO-PERL email lists.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  DavisNetworks.com
  account=&gt;perl,tld=&gt;com,domain=&gt;michaelrdavis
  http://www.davisnetworks.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::Point, Net::GPSD, Net::GPSD::Point, Geo::ECEF, Geo::Functions, Geo::Forward, Geo::Inverse, Geo::Distance, Geo::Ellipsoids, Geo::WebService::Elevation::USGS, DateTime</p>
