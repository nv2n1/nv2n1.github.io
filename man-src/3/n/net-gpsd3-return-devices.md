---
title: "Net::GPSD3::Return::DEVICES(3)"
name: "net-gpsd3-return-devices"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-devices/"
description: "Net::GPSD3::Return::DEVICES – Net::GPSD3 Return DEVICES Object"
---

<p>Net::GPSD3::Return::DEVICES – Net::GPSD3 Return DEVICES Object</p>  <h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the DEVICE object returned by the GPSD daemon.</p> <h2>METHODS</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD object</p> <h3>devices</h3>
<p>Returns a list of device data structures.</p>

<pre>  my @device=$devices-&gt;devices; #({},...)
  my @device=$devices-&gt;devices; #[{},...]
</pre> <h3>Devices</h3>
<p>Returns a list of Net::GPSD3::Return::DEVICES objects.</p>

<pre>  my @device=$devices-&gt;Devices; #(bless{},...)
  my @device=$devices-&gt;Devices; #[bless{},...]
</pre> <h2>BUGS</h2>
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
