---
title: "DateTime::Format::Epoch::JD(3)"
name: "datetime-format-epoch-jd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-jd/"
description: "DateTime::Format::Epoch::JD – Convert DateTimes to/from Julian Days"
---

<p>DateTime::Format::Epoch::JD – Convert DateTimes to/from Julian Days</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::JD;
  my $dt = DateTime::Format::Epoch::JD-&gt;parse_datetime( 2453244.5 );
   # 2004-08-27T00:00:00
  DateTime::Format::Epoch::JD-&gt;format_datetime($dt);
   # 2453244.5
  my $formatter = DateTime::Format::Epoch::JD-&gt;new();
  my $dt2 = $formatter-&gt;parse_datetime( 2453244.5 );
   # 2004-08-27T00:00:00
  $formatter-&gt;format_datetime($dt2);
   # 2453244.5</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the Julian Day number. This is the number of days since noon U.T.C. on January 1, 4713 B.C. (Julian calendar).</p>
<p>This time scale was originally proposed by John Herschel, and is often used in astronomical calculations.</p>
<p>Similar modules are:</p>
<ul> <li>DateTime::Format::Epoch::MJD <p>Implements the &quot;modified Julian Day&quot;, starting at midnight U.T.C., November 17, 1858. This number is always 2,400,000.5 lower than the JD, and this count only uses five digits to specify a date between 1859 and about 2130.</p> </li> <li>DateTime::Format::Epoch::RJD <p>Implements the &quot;reduced Julian Day&quot;, starting at noon U.T.C., November 16, 1858. This number is always 2,400,000 lower than the JD.</p> </li> <li>DateTime::Format::Epoch::TJD <p>Implements the &quot;truncated Julian Day&quot;, starting at midnight U.T.C., May 24, 1968. This number is always 2,440,000,5 lower than the JD. Actually, there is another version of the TJD, defined as JD modulo 10,000. But that one is a bit harder to implement, so you'll have to do with this version of TJD. Or don't use TJD's at all.</p> </li> <li>DateTime::Format::Epoch::RataDie <p>Implements the Rata Die count, starting at January 1, 1 (Gregorian). This count is used by DateTime::Calendar programmers.</p> </li> <li>DateTime::Format::Epoch::Lilian <p>Implements the Lilian count, named after Aloysius Lilian (a 16th century physician) and first used by IBM (a 19th century punched card machine manufacturer). This counts the number of days since the adoption of the Gregorian calendar. Only days are counted, and October 15, 1584 is day 1.</p> </li>
</ul> <h2>METHODS</h2>
<p>Most of the methods are the same as those in DateTime::Format::Epoch. The only difference is the constructor.</p>
<dl> 
<dt>•</dt> 
<dd><b>new()</b> <p>Constructor of the formatter/parser object. It has no parameters.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Eugene van der Pijll. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
