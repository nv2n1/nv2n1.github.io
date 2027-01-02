---
title: "Net::GPSD3::Cache(3)"
name: "net-gpsd3-cache"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-cache/"
description: "Net::GPSD3::Cache – Net::GPSD3 caching object"
---

<p>Net::GPSD3::Cache – Net::GPSD3 caching object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::GPSD3;
  my $cache=Net::GPSD3-&gt;cache; #isa Net::GPSD3::Cache
  $cache-&gt;add($obj);           #obj isa Net::GPSD3::Return::XXX</code></pre> <h2>METHODS</h2> <h3>add</h3>
<p>Adds an object to the cache.</p> <h3>TPV</h3>
<p>Returns the last Net::GPSD3::Return::TPV object reported by gpsd.</p> <h3>SKY</h3>
<p>Returns the last Net::GPSD3::Return::SKY object reported by gpsd.</p> <h3>DEVICES</h3>
<p>Returns the last Net::GPSD3::Return::DEVICES object reported by gpsd.</p> <h3>VERSION</h3>
<p>Returns the last Net::GPSD3::Return::VERSION object reported by gpsd.</p> <h3>ERROR</h3>
<p>Returns the last Net::GPSD3::Return::ERROR object reported by gpsd.</p> <h3>WATCH</h3>
<p>Returns the last Net::GPSD3::Return::WATCH object reported by gpsd.</p> <h3>SUBFRAME</h3>
<p>Returns the last Net::GPSD3::Return::SUBFRAME object reported by gpsd.</p> <h2>BUGS</h2>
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
<p>Net::GPSD3</p>
