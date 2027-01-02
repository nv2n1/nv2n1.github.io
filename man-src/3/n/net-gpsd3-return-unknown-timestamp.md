---
title: "Net::GPSD3::Return::Unknown::Timestamp(3)"
name: "net-gpsd3-return-unknown-timestamp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-unknown-timestamp/"
description: "Net::GPSD3::Return::Unknown::Timestamp – Net::GPSD3 Return Base Class with Timestamp"
---

<p>Net::GPSD3::Return::Unknown::Timestamp – Net::GPSD3 Return Base Class with Timestamp</p> <h2>SYNOPSIS</h2>
<pre><code>  package XXX;
  use base qw{Net::GPSD3::Return::Unknown::Timestamp};</code></pre><h2>DESCRIPTION</h2>
<p>Provides a time, timestamp and datetime methods to a GPSD3 Return object.</p> <h2>METHODS</h2> <h3>time</h3>
<p>Seconds since the Unix epoch, UTC. The value may have a fractional part of up to .01sec precision.</p>
<p>Note: In 2.96 (protocol 3.4) the TPV-&gt;time format changed from unix epoch to W3C, but this method attempts to hide that change from the user.</p>
<p>Since the POSIX standard for the Unix epoch does not use leap seconds but GPS system does I do not recommend that you use this method for time display or storage. This method is purely here for backwards compatibility.</p> <h3>timestamp</h3>
<p>W3C formated timestamp value either directly from the protocol &gt;= 3.4 or calculated &lt; 3.4. The value may have a fractional part of up to .01sec precision.</p>
<p>Note: I expect that in protocol 3.5 the value will be passed directly as TPV-&gt;timestamp</p> <h3>datetime</h3>
<p>Returns a DateTime object</p> <h2>BUGS</h2>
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
<p>Net::GPSD3, Net::GPSD3::Return::Unknown, DateTime::Format::W3CDTF, DateTime</p>
