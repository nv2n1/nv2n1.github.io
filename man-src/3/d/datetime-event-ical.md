---
title: "DateTime::Event::ICal(3)"
name: "datetime-event-ical"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-event-ical/"
description: "DateTime::Event::ICal – Perl DateTime extension for computing rfc2445 recurrences."
---

<p>DateTime::Event::ICal – Perl DateTime extension for computing rfc2445 recurrences.</p> <h2>SYNOPSIS</h2>
<pre><code> use DateTime;
 use DateTime::Event::ICal;
 my $dt = DateTime-&gt;new( year   =&gt; 2000,
                         month  =&gt; 6,
                         day    =&gt; 20,
                       );
 my $set = DateTime::Event::ICal-&gt;recur( 
      dtstart =&gt; $dt,
      freq =&gt;    'daily',
      bymonth =&gt; [ 10, 12 ],
      byhour =&gt;  [ 10 ]
 );
 my $dt_next = $set-&gt;next( $dt );
 my $dt_previous = $set-&gt;previous( $dt );
 my $bool = $set-&gt;contains( $dt );
 my @days = $set-&gt;as_list( start =&gt; $dt1, end =&gt; $dt2 );
 my $iter = $set-&gt;iterator;
 while ( my $dt = $iter-&gt;next ) {
     print ' ', $dt-&gt;datetime;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides convenience methods that let you easily create &quot;DateTime::Set&quot; objects for rfc2445 style recurrences.</p> <h2>USAGE</h2>
<dl> 
<dt>recur</dt> 
<dd>This method returns a DateTime::Set object representing the given recurrence.  <pre>  my $set = DateTime::Event::ICal-&gt;recur( %args );
    </pre> <p>This method takes parameters which correspond to the rule parts specified in section 4.3.10 of RFC 2445. Rather than rewrite that RFC here, you are encouraged to read that first if you want to understand what all these parameters represent.</p> </dd>
</dl> <ul> <li>dtstart <p>A DateTime object, which is the start date.</p> <p>This datetime is not included in the recurrence, unless it satisfies the recurrence's rules.</p> <p>A set can thus be used for creating exclusion rules (rfc2445 &quot;exrule&quot;), which don't include &quot;dtstart&quot;.</p> </li> <li>until <p>A DateTime object which specifies the recurrence's end date. Can also be specified as &quot;dtend&quot;.</p> </li> <li>count <p>A positive number which indicate the total number of recurrences. Giving both a &quot;count&quot; and an &quot;until&quot; parameter is pointless, though it is currently allowed.</p> </li> <li>freq <p>One of:</p>  <pre>   &quot;yearly&quot;, &quot;monthly&quot;, &quot;weekly&quot;, &quot;daily&quot;,
   &quot;hourly&quot;, &quot;minutely&quot;, &quot;secondly&quot;
    </pre> <p>See the &quot;DateTime::Event::Recurrence&quot; documentation for more details on what these mean.</p> </li> <li>interval <p>The interval between recurrences. This is a multiplier for the value specified by &quot;freq&quot;. It defaults to 1.</p> <p>So if you specify a &quot;freq&quot; of &quot;yearly&quot; and an &quot;interval&quot; of 3, that means a recurrence that occurs every three years.</p> </li> <li>wkst <p>Week start day. This can be one of: &quot;mo&quot;, &quot;tu&quot;, &quot;we&quot;, &quot;th&quot;, &quot;fr&quot;, &quot;sa&quot;, &quot;su&quot;. The default is Monday (&quot;mo&quot;).</p> <p><b>Note: this parameter is not yet implemented</b></p> </li> <li>bysecond =&gt; [ list ], byminute =&gt; [ list ], byhour =&gt; [ list ] <p>This should be one or more positive or numbers, specified as a scalar or array reference. Each number represents a second/minute/hour.</p> <p>See RFC 2445, section 4.3.10 for more details.</p> </li> <li>byday =&gt; [ list ] <p>This should be a scalar or array reference containing days of the week, specified as &quot;mo&quot;, &quot;tu&quot;, &quot;we&quot;, &quot;th&quot;, &quot;fr&quot;, &quot;sa&quot;, &quot;su&quot;</p> <p>The day of week may have a prefix:</p>  <pre> &quot;1tu&quot;,  # the first tuesday of month or year
 &quot;-2we&quot;  # the second to last wednesday of month or year
    </pre> <p>See RFC 2445, section 4.3.10 for more details.</p> </li> <li>bymonthday =&gt; [ list ], byyearday =&gt; [ list ] <p>A scalar or array reference containing positive or negative numbers, but not zero. For &quot;bymonthday&quot;, the allowed ranges are -31 to -1. For &quot;byyearday&quot;, the allowed ranges are -366 to -1, and 1 to 366.</p> <p>Day -1 is last day of month or year.</p> <p>See RFC 2445, section 4.3.10 for more details.</p> </li> <li>byweekno =&gt; [ list ] <p>A scalar or array reference containing positive or negative numbers, but not zero. The allowed ranges are -53 to -1, and 1 to 53.</p> <p>The first week of year is week 1.</p> <p>The default week start day is Monday.</p> <p>Week -1 is the last week of year.</p> <p>See RFC 2445, section 4.3.10 for more details.</p> </li> <li>bymonth =&gt; [ list ] <p>A scalar or array reference containing positive or negative numbers, from -12 to -1 and 1 to 12.</p> <p>Month -1 is December.</p> <p>See RFC 2445, section 4.3.10 for more details.</p> </li> <li>bysetpos =&gt; [ list ] <p>This can be either a scalar or an array reference of positive and negative numbers from -366 to -1, and 1 to 366. This parameter is used in conjunction with one of the other &quot;by...&quot; parameters.</p> <p>See RFC 2445, section 4.3.10 for more details.</p> </li>
</ul>  <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock fglock@gmail.com</p> <h2>CREDITS</h2>
<p>The API was developed with help from the people in the datetime@perl.org list.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>DateTime Web page &lt;http://datetime.perl.org/&gt;</p>
<p>The DateTime module.</p>
<p>DateTime::Event::Recurrence - simple rule-based recurrences.</p>
<p>DateTime::Format::ICal - can parse rfc2445 recurrences.</p>
<p>DateTime::Set - recurrences defined by callback subroutines.</p>
<p>DateTime::Event::Cron - recurrences defined by &quot;cron&quot; rules.</p>
<p>DateTime::SpanSet</p>
<p>RFC2445 &lt;http://www.ietf.org/rfc/rfc2445.txt&gt; - Internet Calendaring and Scheduling Core Object Specification.</p>
