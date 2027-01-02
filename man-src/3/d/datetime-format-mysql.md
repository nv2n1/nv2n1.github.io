---
title: "DateTime::Format::MySQL(3)"
name: "datetime-format-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-mysql/"
description: "DateTime::Format::MySQL – Parse and format MySQL dates and times"
---

<p>DateTime::Format::MySQL – Parse and format MySQL dates and times</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::MySQL;
  my $dt = DateTime::Format::MySQL-&gt;parse_datetime( '2003-01-16 23:12:01' );
  # 2003-01-16 23:12:01
  DateTime::Format::MySQL-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>This module understands the formats used by MySQL for its DATE, DATETIME, TIME, and TIMESTAMP data types. It can be used to parse these formats in order to create DateTime objects, and it can take a DateTime object and produce a string representing it in the MySQL format.</p> <h2>METHODS</h2>
<p>This class offers the following methods. All of the parsing methods set the returned DateTime object's time zone to the floating time zone, because MySQL does not provide time zone information.</p>
<ul> <li>parse_datetime($string)</li> <li>parse_date($string)</li> <li>parse_timestamp($string) <p>Given a value of the appropriate type, this method will return a new &quot;DateTime&quot; object. The time zone for this object will always be the floating time zone, because by MySQL stores the local datetime, not UTC.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>format_date($datetime)</li> <li>format_time($datetime)</li> <li>format_datetime($datetime) <p>Given a &quot;DateTime&quot; object, this methods returns an appropriately formatted string.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2014 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>http://datetime.perl.org/</p>
