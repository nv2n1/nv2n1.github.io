---
title: "DateTime::Format::SQLite(3)"
name: "datetime-format-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-sqlite/"
description: "DateTime::Format::SQLite – Parse and format SQLite dates and times"
---

<p>DateTime::Format::SQLite – Parse and format SQLite dates and times</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::SQLite;
  my $dt = DateTime::Format::SQLite-&gt;parse_datetime( '2003-01-16 23:12:01' );
  # 2003-01-16 23:12:01
  DateTime::Format::SQLite-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>This module understands the formats used by SQLite for its &quot;date&quot;, &quot;datetime&quot; and &quot;time&quot; functions. It can be used to parse these formats in order to create DateTime objects, and it can take a DateTime object and produce a timestring accepted by SQLite.</p>
<p><b>NOTE:</b> SQLite does not have real date/time types but stores everything as strings. This module deals with the date/time strings as understood/returned by SQLite's &quot;date&quot;, &quot;time&quot;, &quot;datetime&quot;, &quot;julianday&quot; and &quot;strftime&quot; SQL functions. You will usually want to store your dates in one of these formats.</p> <h2>METHODS</h2>
<p>This class offers the methods listed below. All of the parsing methods set the returned DateTime object's time zone to the <b>UTC</b> zone because SQLite does always uses UTC for date calculations. This means your dates may seem to be one day off if you convert them to local time.</p>
<ul> <li>parse_datetime($string) <p>Given a $string representing a date, this method will return a new &quot;DateTime&quot; object.</p> <p>The $string may be in any of the formats understood by SQLite's &quot;date&quot;, &quot;time&quot;, &quot;datetime&quot;, &quot;julianday&quot; and &quot;strftime&quot; SQL functions or it may be in the format returned by these functions (except &quot;strftime&quot;, of course).</p> <p>The time zone for this object will always be in UTC because SQLite assumes UTC for all date calculations.</p> <p>If $string contains no date, the parser assumes 2000-01-01 (just like SQLite).</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_date($string)</li> <li>parse_time($string)</li> <li>parse_julianday($string) <p>These are aliases for &quot;parse_datetime&quot;, for symmetry with &quot;format_<i>*</i>&quot; functions.</p> </li> <li>format_date($datetime) <p>Given a &quot;DateTime&quot; object, this methods returnes a string in the format YYYY-MM-DD, i.e. in the same format SQLite's &quot;date&quot; function uses.</p> </li> <li>format_time($datetime) <p>Given a &quot;DateTime&quot; object, this methods returnes a string in the format HH:MM:SS, i.e. in the same format SQLite's &quot;time&quot; function uses.</p> </li> <li>format_datetime($datetime) <p>Given a &quot;DateTime&quot; object, this methods returnes a string in the format YYYY-MM-DD HH:MM:SS, i.e. in the same format SQLite's &quot;datetime&quot; function uses.</p> </li> <li>format_julianday($datetime) <p>Given a &quot;DateTime&quot; object, this methods returnes a string in the format DDDDDDDDDD, i.e. in the same format SQLite's &quot;julianday&quot; function uses.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
<p>based on &quot;DateTime::Format::MySQL&quot; by David Rolsky.</p> <h2></h2>
<p>Copyright © 2008 Claus Färber.</p>
<p>Copyright © 2003 David Rolsky.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>http://datetime.perl.org/</p>
<p>http://www.sqlite.org/lang_datefunc.html</p>
