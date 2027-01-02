---
title: "Net::GPSD3::Return::TPV(3)"
name: "net-gpsd3-return-tpv"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-tpv/"
description: "Net::GPSD3::Return::TPV – Net::GPSD3 Return TPV Object"
---

<p>Net::GPSD3::Return::TPV – Net::GPSD3 Return TPV Object</p> <h2>SYNOPSIS</h2>
<pre><code>  printf "Time: %s, Lat: %s, Lon: %s\n", $object-&gt;time, $object-&gt;lat, $object-&gt;lon;</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the Time-Velocity-Position (TVP) object returned by the GPSD daemon.</p>
<p>Example JSON objects:</p>
<p><i>Protocol 3.1 Versions</i></p>

<pre>  {
    &quot;class&quot;:&quot;TPV&quot;,
    &quot;tag&quot;:&quot;MID2&quot;,
    &quot;device&quot;:&quot;/dev/ttyUSB0&quot;,
    &quot;time&quot;:1253593085.470,
    &quot;ept&quot;:0.005,
    &quot;lat&quot;:38.88945123,
    &quot;lon&quot;:-77.03522143,
    &quot;track&quot;:171.7249,
    &quot;speed&quot;:0.467,
    &quot;mode&quot;:2
  }
  {
    &quot;class&quot;:&quot;TPV&quot;,
    &quot;tag&quot;:&quot;MID2&quot;,
    &quot;device&quot;:&quot;/dev/ttyUSB0&quot;,
    &quot;time&quot;:1253593667.430,
    &quot;ept&quot;:0.005,
    &quot;lat&quot;:38.88945123,
    &quot;lon&quot;:-77.03522143,
    &quot;alt&quot;:146.911,
    &quot;track&quot;:180.0000,
    &quot;speed&quot;:0.194,
    &quot;climb&quot;:-0.157,
    &quot;mode&quot;:3
  }
</pre>
<p><i>Protocol 3.4 Version</i></p>

<pre>  {
    &quot;class&quot;:&quot;TPV&quot;,
    &quot;tag&quot;:&quot;0x0106&quot;,
    &quot;device&quot;:&quot;/dev/cuaU0&quot;,
    &quot;time&quot;:&quot;2011-03-20T06:51:59.12Z&quot;,
    &quot;ept&quot;:0.005,
    &quot;lat&quot;:37.371427205,
    &quot;lon&quot;:-122.015179890,
    &quot;alt&quot;:25.789,
    &quot;epx&quot;:1.926,
    &quot;epy&quot;:1.808,
    &quot;epv&quot;:6.497,
    &quot;track&quot;:0.0000,
    &quot;speed&quot;:0.000,
    &quot;climb&quot;:0.000,
    &quot;eps&quot;:3.85,
    &quot;mode&quot;:3
  }
</pre> <h2>METHODS PROPERTIES</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD object</p> <h3>device</h3>
<p>Name of originating device.</p> <h3>tag</h3>
<p>Type tag associated with this GPS sentence; from an NMEA device this is just the NMEA sentence type.</p> <h3>mode</h3>
<p>NMEA mode: %d, 0=no mode value yet seen, 1=no fix, 2=2D, 3=3D.</p> <h3>time</h3>
<p>Seconds since the Unix epoch, UTC. The value may have a fractional part of up to .01sec precision.</p>
<p>Note: In 2.96 (protocol 3.4) the TPV-&gt;time format changed from unix epoch to W3C, but this method hides that from the user.</p> <h3>timestamp</h3>
<p>W3C formated timestamp value either directly from the protocol &gt;= 3.4 or calculated &lt; 3.4. The value may have a fractional part of up to .01sec precision.</p>
<p>Note: I expect that in protocol 3.5 the value will be passed directly as TPV-&gt;timestamp</p> <h3>datetime</h3>
<p>Returns a DateTime object</p> <h3>lat</h3>
<p>Latitude in degrees: +/- signifies West/East</p> <h3>lon</h3>
<p>Longitude in degrees: +/- signifies North/South.</p> <h3>alt</h3>
<p>Altitude in meters.</p> <h3>speed</h3>
<p>Speed over ground, meters per second.</p> <h3>track</h3>
<p>Course over ground, degrees from true north.</p> <h3>climb</h3>
<p>Climb (postive) or sink (negative) rate, meters per second.</p> <h3>ept</h3>
<p>Estimated timestamp error (%f, seconds, 95% confidence).</p> <h3>epx</h3> <h3>epy</h3>
<p>Latitude error estimate in meters, 95% confidence.</p> <h3>epv</h3>
<p>Estimated vertical error in meters, 95% confidence.</p> <h3>eps</h3>
<p>Speed error estimate in meters/sec, 95% confifdence.</p> <h3>epd</h3>
<p>Direction error estinmate in degrees, 95% confifdence.</p> <h3>epc</h3>
<p>Climb/sink error estinmate in meters/sec, 95% confifdence.</p> <h2>METHODS VALUE ADDED</h2> <h3>point</h3>
<p>Returns a GPS::Point Object</p> <h2>BUGS</h2>
<p>Log on RT and Send to gpsd-dev email list</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p>
<p>Try gpsd-dev email list</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  STOP, LLC
  domain=&gt;michaelrdavis,tld=&gt;com,account=&gt;perl
  http://www.stopllc.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Net::GPSD3, GPS::Point, Net::GPSD3::Return::Unknown</p>
