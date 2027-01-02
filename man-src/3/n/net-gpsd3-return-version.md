---
title: "Net::GPSD3::Return::VERSION(3)"
name: "net-gpsd3-return-version"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-version/"
description: "Net::GPSD3::Return::VERSION – Net::GPSD3 Return VERSION Object"
---

<p>Net::GPSD3::Return::VERSION – Net::GPSD3 Return VERSION Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::GPSD3;
  my $gpsd=Net::GPSD3-&gt;new;
  $gpsd-&gt;poll; #Sets VERSION and DEVICES in cache
  my $v=$gpsd-&gt;cache-&gt;VERSION;
  printf "Class: %s\nRelease: %s\nRevision: %s\nProtocol: %s\n", 
         $v-&gt;class,
         $v-&gt;release,
         $v-&gt;revision,
         $v-&gt;protocol;</code></pre><p>Returns something like this.</p><pre><code>  Class: VERSION
  Release: 2.96~dev
  Revision: 2011-03-17T02:51:23
  Protocol: 3.4</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the VERSION object returned by the GPSD daemon.</p> <h2>METHODS</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD3 object</p> <h3>release</h3> <h3>rev, revision</h3> <h3>proto, protocol</h3> <h3>proto_major</h3> <h3>proto_minor</h3> <h2>BUGS</h2>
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
