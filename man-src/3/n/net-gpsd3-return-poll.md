---
title: "Net::GPSD3::Return::POLL(3)"
name: "net-gpsd3-return-poll"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-poll/"
description: "Net::GPSD3::Return::POLL – Net::GPSD3 Return POLL Object"
---

<p>Net::GPSD3::Return::POLL – Net::GPSD3 Return POLL Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::GPSD3;
  use Data::Dumper qw{Dumper};
  my $gpsd = Net::GPSD3-&gt;new;
  my $poll = $gpsd-&gt;poll;
  print Dumper($poll);</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the POLL object returned by the GPSD daemon.</p> <h2>METHODS</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD3 object</p> <h3>time</h3> <h3>timestamp</h3> <h3>datetime</h3> <h3>active</h3> <h3>fix, tpv</h3>
<p>Returns the first fix from the Fixes array or undef if none.</p>

<pre>  my $fix=$poll-&gt;fix #isa Net::GPSD3::Return::TPV or undef
</pre>
<p>Note: I will try to keep this method consistent</p> <h3>Fixes</h3>
<p>Object wrapper around JSON data</p>

<pre>  my $fix=$poll-&gt;Fixes #isa [] of Net::GPSD3::Return::TPV objects
  my @fix=$poll-&gt;Fixes #isa () of Net::GPSD3::Return::TPV objects
</pre>
<p>Note: I'm not sure why this is an array from the protocol but do not count on this staying the same</p> <h3>sky</h3>
<p>Returns the first object from the Skyviews array or undef if none.</p>

<pre>  my $sky=$poll-&gt;sky #isa Net::GPSD3::Return::SKY or undef
</pre>
<p>Note: I will try to keep this method consistent</p> <h3>Skyviews</h3>
<p>Object wrapper around JSON data</p>

<pre>  my $sky=$poll-&gt;Skyviews #isa [] of Net::GPSD3::Return::SKY objects
  my @sky=$poll-&gt;Skyviews #isa () of Net::GPSD3::Return::SKY objects
</pre>
<p>Note: I'm not sure why this is an array from the protocol but do not count on this staying the same</p> <h3>Gst</h3>
<p>Object wrapper around JSON data</p>

<pre>  my $gst=$poll-&gt;Gst #isa [] of Net::GPSD3::Return::GST objects
  my @gst=$poll-&gt;Gst #isa () of Net::GPSD3::Return::GST objects
</pre>
<p>Note: I'm not sure why this is an array from the protocol but do not count on this staying the same</p> <h2>BUGS</h2>
<p>Log on RT and send to gpsd-dev email list</p> <h2>SUPPORT</h2>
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
