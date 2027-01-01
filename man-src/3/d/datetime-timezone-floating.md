---
title: "DateTime::TimeZone::Floating(3)"
name: "datetime-timezone-floating"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-floating/"
description: "DateTime::TimeZone::Floating – A time zone that is always local"
---

<p>DateTime::TimeZone::Floating – A time zone that is always local</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $floating_tz = DateTime::TimeZone::Floating-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to provide the DateTime::TimeZone API needed by DateTime.pm, but for floating times, as defined by the RFC 2445 spec. A floating time has no time zone, and has an effective offset of zero.</p> <h2>USAGE</h2>
<p>This class has the same methods as a real time zone object. The short_name_for_datetime() method returns the string &quot;floating&quot; and the category() method returns &quot;undef&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
