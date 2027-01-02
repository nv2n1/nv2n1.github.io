---
title: "DateTime::Format::Epoch(3)"
name: "datetime-format-epoch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch/"
description: "DateTime::Format::Epoch – Convert DateTimes to/from epoch seconds"
---

<p>DateTime::Format::Epoch – Convert DateTimes to/from epoch seconds</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch;
  my $dt = DateTime-&gt;new( year =&gt; 1970, month =&gt; 1, day =&gt; 1 );
  my $formatter = DateTime::Format::Epoch-&gt;new(
                      epoch          =&gt; $dt,
                      unit           =&gt; 'seconds',
                      type           =&gt; 'int',    # or 'float', 'bigint'
                      skip_leap_seconds =&gt; 1,
                      start_at       =&gt; 0,
                      local_epoch    =&gt; undef,
                  );
  my $dt2 = $formatter-&gt;parse_datetime( 1051488000 );
   # 2003-04-28T00:00:00
  $formatter-&gt;format_datetime($dt2);
   # 1051488000</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the number of seconds since a given epoch. It can also do the reverse.</p> <h2>METHODS</h2>
<ul> <li>new( ... ) <p>Constructor of the formatter/parser object. It can take the following parameters: &quot;epoch&quot;, &quot;unit&quot;, &quot;type&quot;, &quot;skip_leap_seconds&quot;, &quot;start_at&quot;, &quot;local_epoch&quot; and &quot;dhms&quot;.</p> <p>The epoch parameter is the only required parameter. It should be a DateTime object (or at least, it has to be convertible to a DateTime object). This datetime is the starting point of the day count, and is usually numbered 0. If you want to start at a different value, you can use the start_at parameter.</p> <p>The unit parameter can be &quot;seconds&quot;, &quot;milliseconds, &quot;microseconds&quot; or &quot;nanoseconds&quot;. The default is &quot;seconds&quot;. If you need any other unit, you must specify the number of units per second. If you specify a number of units per second below 1, the unit will be longer than a second. In this way, you can count days: unit =&gt; 1/86_400.</p> <p>The type parameter specifies the type of the return value. It can be &quot;int&quot; (returns integer value), &quot;float&quot; (returns floating point value), or &quot;bigint&quot; (returns Math::BigInt value). The default is either &quot;int&quot; (if the unit is &quot;seconds&quot;), or &quot;bigint&quot; (if the unit is nanoseconds).</p> <p>The default behaviour of this module is to skip leap seconds. This is what (most versions of?) UNIX do. If you want to include leap seconds, set skip_leap_seconds to false.</p> <p>Some operating systems use an epoch defined in the local timezone of the computer. If you want to use such an epoch in this module, you have two options. The first is to submit a DateTime object with the appropriate timezone. The second option is to set the local_epoch parameter to a true value. In this case, you should submit an epoch with a floating timezone. The exact epoch used in &quot;format_datetime&quot; will then depend on the timezone of the object you pass to &quot;format_datetime&quot;.</p> <p>Most often, the time since an epoch is given in seconds. In some circumstances however it is expressed as a number of days, hours, minutes and seconds. This is done by NASA, for the so called Mission Elapsed Time. For example, 2/03:45:18 MET means it has been 2 days, 3 hours, 45 minutes, and 18 seconds since liftoff. If you set the dhms parameter to true, format_datetime returns a four element list, containing the number of days, hours, minutes and seconds, and parse_datetime accepts the same four element list.</p> </li> <li>format_datetime($datetime) <p>Given a DateTime object, this method returns the number of seconds since the epoch.</p> </li> <li>parse_datetime($secs) <p>Given a number of seconds, this method returns the corresponding DateTime object.</p> </li>
</ul> <h2>BUGS</h2>
<p>I think there's a problem when you define a count that does not skip leap seconds, and uses the local timezone. Don't do that.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006 Eugene van der Pijll. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
