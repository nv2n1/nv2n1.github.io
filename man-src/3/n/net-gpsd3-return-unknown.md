---
title: "Net::GPSD3::Return::Unknown(3)"
name: "net-gpsd3-return-unknown"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-unknown/"
description: "Net::GPSD3::Return::Unknown – Net::GPSD3 Return Base Class"
---

<p>Net::GPSD3::Return::Unknown – Net::GPSD3 Return Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw{Net::GPSD3::Return::Unknown};</code></pre><h2>DESCRIPTION</h2>
<p>Provides the base Perl object interface to all objects returned by the GPSD daemon. This class is also used if the class is unknown.</p> <h2>METHODS</h2> <h3>parent</h3>
<p>Returns the parent Net::GPSD3 object</p> <h3>class</h3>
<p>Returns the class string for the particular JSON message. Classes in all upper case are from gpsd. Classes with initial capital letter are from this Perl package. Class in all lower case are currently reserved. Private extension classes should use camel case.</p> <h3>string</h3>
<p>This is the JSON string as passed over the TCP connection.</p> <h2>BUGS</h2>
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
<p>Net::GPSD3, Net::GPSD3::Base</p>
