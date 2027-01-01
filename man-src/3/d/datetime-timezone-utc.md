---
title: "DateTime::TimeZone::UTC(3)"
name: "datetime-timezone-utc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-utc/"
description: "DateTime::TimeZone::UTC – The UTC time zone"
---

<p>DateTime::TimeZone::UTC – The UTC time zone</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $utc_tz = DateTime::TimeZone::UTC-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to provide the DateTime::TimeZone API needed by DateTime.pm for the UTC time zone, which is not explicitly included in the Olson time zone database.</p>
<p>The offset for this object will always be zero.</p> <h2>USAGE</h2>
<p>This class has the same methods as a real time zone object, but the category() method returns undef and is_utc() returns true.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
