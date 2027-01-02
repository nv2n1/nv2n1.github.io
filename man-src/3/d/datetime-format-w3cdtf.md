---
title: "DateTime::Format::W3CDTF(3)"
name: "datetime-format-w3cdtf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-w3cdtf/"
description: "DateTime::Format::W3CDTF – Parse and format W3CDTF datetime strings"
---

<p>DateTime::Format::W3CDTF – Parse and format W3CDTF datetime strings</p> <h2>VERSION</h2>
<p>This document describes DateTime::Format::W3CDTF version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::W3CDTF;
  my $w3c = DateTime::Format::W3CDTF-&gt;new(strict =&gt; 1);
  my $dt = $w3c-&gt;parse_datetime( '2003-02-15T13:50:05-05:00' );
  # 2003-02-15T13:50:05-05:00
  $w3c-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>This module understands the W3CDTF date/time format, an ISO 8601 profile, defined at http://www.w3.org/TR/NOTE-datetime. This format as the native date format of RSS 1.0.</p>
<p>It can be used to parse these formats in order to create the appropriate objects.</p> <h2>METHODS</h2>
<p>This API is currently experimental and may change in the future.</p>
<ul> <li><b>new()</b> <p>Returns a new W3CDTF parser object. Accepts a single &quot;strict&quot; option:</p>  <pre>  DateTime::Format::W3CDTF-&gt;new(strict =&gt; 1);
    </pre> <p>If true, <b>parse_datetime()</b> and <b>format_datetime()</b> will only accept and return strings in W3CDTF format, respectively. In particular, the W3CDTF format requires all time components to have timezones.</p> <p>If false, timezones are optional.</p> </li> <li>parse_datetime($string) <p>Given a W3CDTF datetime string, this method will return a new &quot;DateTime&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>format_datetime($datetime) <p>Given a &quot;DateTime&quot; object, this methods returns a W3CDTF datetime string.</p> <p>NOTE: As of version 0.4, format_datetime no longer attempts to truncate datetimes without a time component. This is due to the fact that &quot;DateTime&quot; doesn't distinguish between a date with no time component, and midnight.</p> </li> <li>format_date($datetime) <p>Given a &quot;DateTime&quot; object, return a W3CDTF datetime string without the time component.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://datetime.perl.org/?MailingList for details.</p>
<p>Please submit bugs to the CPAN RT system at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=datetime-format-w3cdtf or via email at bug-datetime-format-w3cdtf@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CREDITS</h2>
<p>This module is maintained by Gregory Todd Williams &lt;gwilliams@cpan.org&gt;. It was originally created by Kellan Elliott-McCrea &lt;kellan@protest.net&gt;.</p>
<p>This module was inspired by DateTime::Format::ICal</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (c) 2003 Kellan Elliott-McCrea</p>
<p>Portions of the code in this distribution are derived from other works. Please see the CREDITS file for more details.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>http://datetime.perl.org/</p>
