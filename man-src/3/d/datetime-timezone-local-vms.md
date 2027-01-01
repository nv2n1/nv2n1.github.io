---
title: "DateTime::TimeZone::Local::VMS(3)"
name: "datetime-timezone-local-vms"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-local-vms/"
description: "DateTime::TimeZone::Local::VMS – Determine the local system's time zone on VMS"
---

<p>DateTime::TimeZone::Local::VMS – Determine the local system's time zone on VMS</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tz = DateTime::TimeZone-&gt;new( name =&gt; 'local' );
  my $tz = DateTime::TimeZone::Local-&gt;TimeZone();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for determining the local time zone on a VMS platform.</p>
<p>NOTE: This is basically a stub pending an implementation by someone who knows something about VMS.</p> <h2>HOW THE TIME ZONE IS DETERMINED</h2>
<p>This class tries the following methods of determining the local time zone:</p>
<dl> 
<dt>•</dt> 
<dd>%ENV <p>We check the following environment variables:</p> </dd>
</dl> <ul> <li>TZ</li> <li>SYS$TIMEZONE_RULE</li> <li>SYS$TIMEZONE_NAME</li> <li>UCX$TZ</li> <li>TCPIP$TZ</li>
</ul>  <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
