---
title: "Net::GPSD3::Return::Satellite(3)"
name: "net-gpsd3-return-satellite"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-satellite/"
description: "Net::GPSD3::Return::Satellite – Net::GPSD3 Return Satellite Object"
---

<p>Net::GPSD3::Return::Satellite – Net::GPSD3 Return Satellite Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::GPSD3 0.13;
  my $gpsd = Net::GPSD3-&gt;new;
  my $poll = $gpsd-&gt;poll;  #new method in 0.12
  my $sky  = $poll-&gt;sky;   #new method in 0.13
  printf "Reported: %s, Used: %s\n", $sky-&gt;reported, $sky-&gt;used;
  printf "PRN: %s\n", join(", ", map {$_-&gt;used ? $_-&gt;prn : "-".$_-&gt;prn} $sky-&gt;Satellites);</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the Satellite data structure returned by the GPSD daemon.</p>
<p>An example JSON string:</p>

<pre>  {&quot;PRN&quot;:15,&quot;el&quot;:77,&quot;az&quot;:123,&quot;ss&quot;:0, &quot;used&quot;:false},
</pre> <h2>METHODS</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD object</p> <h3>PRN, prn</h3>
<p>Returns the GPS Satellites Pseudo Random Number Identifier</p> <h3>used</h3>
<p>Returns a JSON::XS::Boolean true or false object.</p> <h3>az, azimuth</h3>
<p>Returns the azimuth, degrees from true north.</p> <h3>el, elevation</h3>
<p>Returns the Elevation in degrees.</p> <h3>ss</h3>
<p>Signal strength in dBHz.</p>
<p>Note: C/N0 is dBHz usually, but trimbles can also emit poorly specified Amplitude Measurement Units.</p> <h2>BUGS</h2>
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
<p>Net::GPSD3, Net::GPSD3::Return::Unknown</p>
