---
title: "DateTime::TimeZone::OffsetOnly(3)"
name: "datetime-timezone-offsetonly"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-offsetonly/"
description: "DateTime::TimeZone::OffsetOnly – A DateTime::TimeZone object that just contains an offset"
---

<p>DateTime::TimeZone::OffsetOnly – A DateTime::TimeZone object that just contains an offset</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $offset_tz = DateTime::TimeZone-&gt;new( name =&gt; '-0300' );</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to provide the DateTime::TimeZone API needed by DateTime.pm, but with a fixed offset. An object in this class always returns the same offset as was given in its constructor, regardless of the date.</p> <h2>USAGE</h2>
<p>This class has the same methods as a real time zone object, but the category() method returns undef.</p> <h3>DateTime::TimeZone::OffsetOnly-&gt;new ( offset =&gt; $offset )</h3>
<p>The value given to the offset parameter must be a string such as &quot;+0300&quot;. Strings will be converted into numbers by the DateTime::TimeZone::offset_as_seconds() function.</p> <h3>$tz-&gt;offset_for_datetime( $datetime )</h3>
<p>No matter what date is given, the offset provided to the constructor is always used.</p> <h3>$tz-&gt;<b>name()</b></h3>
<p>This returns the offset string form.</p> <h3>$tz-&gt;<b>short_name_for_datetime()</b></h3>
<p>This returns the offset string form.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
