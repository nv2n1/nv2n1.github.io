---
title: "Net::GPSD3::Return::GST(3)"
name: "net-gpsd3-return-gst"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-gst/"
description: "Net::GPSD3::Return::GST – Net::GPSD3 Return GST Object"
---

<p>Net::GPSD3::Return::GST – Net::GPSD3 Return GST Object</p>  <h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the GST (GPS Pseudorange Noise Statistics) object returned by the GPSD daemon.</p>

<pre>  {
    'class' =&gt; 'GST',
    'device' =&gt; '/dev/cuaU0',
    'tag' =&gt; '0x0130',
    'time' =&gt; '1970-01-01T00:00:00.00Z',
    'lat' =&gt; '0',
    'lon' =&gt; '0',
    'alt' =&gt; '0.002',
    'rms' =&gt; '0',
    'orient' =&gt; '0',
    'major' =&gt; '0'
    'minor' =&gt; '-0',
  }
</pre> <h2>METHODS PROPERTIES</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Returns the parent Net::GPSD3 object</p> <h3>device</h3> <h3>tag</h3> <h3>time</h3>
<p>Returns a unix epoch time</p> <h3>timestamp</h3>
<p>Returns a W3C formated date</p> <h3>datetime</h3>
<p>Returns a DateTime object</p> <h3>rms</h3>
<p>Total RMS standard deviation of ranges inputs to the navigation solution</p> <h3>major</h3>
<p>Standard deviation (meters) of semi-major axis of error ellipse</p> <h3>minor</h3>
<p>Standard deviation (meters) of semi-minor axis of error ellipse</p> <h3>orient</h3>
<p>Orientation of semi-major axis of error ellipse (true north degrees)</p> <h3>lat</h3>
<p>Standard deviation (meters) of latitude error</p> <h3>lon</h3>
<p>Standard deviation (meters) of longitude error</p> <h3>alt</h3>
<p>Standard deviation (meters) of altitude error</p> <h2>BUGS</h2>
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
<p>Net::GPSD3, Net::GPSD3::Return::Unknown::Timestamp</p>
