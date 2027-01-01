---
title: "DateTime::TimeZone::OlsonDB(3)"
name: "datetime-timezone-olsondb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-olsondb/"
description: "DateTime::TimeZone::OlsonDB – An object to represent an Olson time zone database"
---

<p>DateTime::TimeZone::OlsonDB – An object to represent an Olson time zone database</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  none yet</code></pre><h2>DESCRIPTION</h2>
<p>This module parses the Olson database time zone definition files and creates various objects representing time zone data.</p>
<p>Each time zone is broken down into several parts. The first piece is an observance, which is an offset from UTC and an abbreviation. A single zone may contain many observances, reflecting historical changes in that time zone over time. An observance may also refer to a set of rules.</p>
<p>Rules are named, and may apply to many different zones. For example, the &quot;US&quot; rules apply to most of the time zones in the US, unsurprisingly. Rules are made of an offset from standard time and a definition of when that offset changes. Changes can be a one time thing, or they can recur at regular times through a span of years.</p>
<p>Each rule may have an associated letter, which is used to generate an abbreviated name for the time zone, along with the offset's abbreviation. For example, if the offset's abbreviation is &quot;C%sT&quot;, and the a rule specifies the letter &quot;S&quot;, then the abbreviation when that rule is in effect is &quot;CST&quot;.</p> <h2>USAGE</h2>
<p>Not yet documented. This stuff is a mess.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
