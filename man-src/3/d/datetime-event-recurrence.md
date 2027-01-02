---
title: "DateTime::Event::Recurrence(3)"
name: "datetime-event-recurrence"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-event-recurrence/"
description: "DateTime::Event::Recurrence – DateTime::Set extension for create basic recurrence sets"
---

<p>DateTime::Event::Recurrence – DateTime::Set extension for create basic recurrence sets</p> <h2>SYNOPSIS</h2>
<pre><code> use DateTime;
 use DateTime::Event::Recurrence;
 
 my $dt = DateTime-&gt;new( year   =&gt; 2000,
                         month  =&gt; 6,
                         day    =&gt; 20,
                       );
 my $daily_set = DateTime::Event::Recurrence-&gt;daily;
 my $dt_next = $daily_set-&gt;next( $dt );
 my $dt_previous = $daily_set-&gt;previous( $dt );
 my $bool = $daily_set-&gt;contains( $dt );
 my @days = $daily_set-&gt;as_list( start =&gt; $dt1, end =&gt; $dt2 );
 my $iter = $daily_set-&gt;iterator;
 while ( my $dt = $iter-&gt;next ) {
     print ' ', $dt-&gt;datetime;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides convenience methods that let you easily create &quot;DateTime::Set&quot; objects for various recurrences, such as &quot;once a month&quot; or &quot;every day&quot;. You can also create more complicated recurrences, such as &quot;every Monday, Wednesday and Thursday at 10:00 AM and 2:00 PM&quot;.</p> <h2>USAGE</h2>
<dl> 
<dt>•</dt> 
<dd>yearly monthly weekly daily hourly minutely secondly <p>These methods all return a new &quot;DateTime::Set&quot; object representing the given recurrence.</p>  <pre>  my $daily_set = DateTime::Event::Recurrence-&gt;daily;
    </pre> <p>If no parameters are given, then the set members each occur at the <i>beginning</i> of the specified recurrence.</p> <p>For example, by default, the &quot;monthly()&quot; method returns a set containing the first day of each month.</p> <p>Without parameters, the &quot;weekly()&quot; method returns a set containing <i>Mondays</i>.</p> <p>However, you can pass in parameters to alter where these datetimes fall. The parameters are the same as those given to the &quot;DateTime::Duration&quot; constructor for specifying the length of a duration. For example, to create a set representing a daily recurrence at 10:30 each day, we write this:</p>  <pre>  my $daily_at_10_30_set =
      DateTime::Event::Recurrence-&gt;daily( hours =&gt; 10, minutes =&gt; 30 );
    </pre> <p>To represent every <i>Tuesday</i> (second day of the week):</p>  <pre>  my $weekly_on_tuesday_set =
      DateTime::Event::Recurrence-&gt;weekly( days =&gt; 2 );
    </pre> <p>A negative duration counts backwards from the end of the period. This is done in the same manner as is specified in RFC 2445 (iCal).</p> <p>Negative durations are useful for creating recurrences such as the <i>last day of each month</i>:</p>  <pre>  my $last_day_of_month_set =
      DateTime::Event::Recurrence-&gt;monthly( days =&gt; -1 );
    </pre> <p>You can also provide multiple sets of duration arguments, such as this:</p>  <pre>    my $set = DateTime::Event::Recurrence-&gt;daily
                  ( hours =&gt;   [ 10, 14,  -1 ],
                    minutes =&gt; [ 15, 30, -15 ],
                  );
    </pre> <p>This specifies a recurrence occurring every day at these 9 different times:</p>  <pre>  10:15,  10:30,  10:45,   # +10h         ( +15min / +30min / last 15min (-15) )
  14:15,  14:30,  14:45,   # +14h         ( +15min / +30min / last 15min (-15) )
  23:15,  23:30,  23:45,   # last 1h (-1) ( +15min / +30min / last 15min (-15) )
    </pre> <p>To create a set of recurrences occurring every thirty seconds, we could do this:</p>  <pre>    my $every_30_seconds_set =
        DateTime::Event::Recurrence-&gt;minutely( seconds =&gt; [ 0, 30 ] );
    </pre> <p>The following is also valid. See the section on the &quot;interval&quot; parameter:</p>  <pre>    my $every_30_seconds_set =
        DateTime::Event::Recurrence-&gt;secondly( interval =&gt; 30 );
    </pre> </dd>
</dl> <h3>Invalid DateTimes</h3>
<p>Invalid values are skipped at run time.</p>
<p>For example, when days are added to a month, the result is checked for a nonexisting day (such as 31 or 30), and the invalid datetimes are skipped.</p>
<p>Another example of this would be creating a set via the &quot;daily()&quot; method and specifying &quot;hours =&gt; 25&quot;.</p> <h3>The &quot;days&quot; Parameter</h3>
<p>The &quot;days&quot; parameter can be combined with yearly, monthly, and weekly recurrences, resulting in six possible meanings:</p>

<pre>    # tuesday of every week
    my $set = DateTime::Event::Recurrence-&gt;weekly( days =&gt; 2 );
    # 10th day of every month
    my $set = DateTime::Event::Recurrence-&gt;monthly( days =&gt; 10 );
    # second full week of every month, on tuesday
    my $set = DateTime::Event::Recurrence-&gt;monthly( weeks =&gt; 2, days =&gt; 2 );
    # 10th day of every year
    my $set = DateTime::Event::Recurrence-&gt;yearly( days =&gt; 10 );
    # 10th day of every december
    my $set = DateTime::Event::Recurrence-&gt;yearly( months =&gt; 12, days =&gt; 10 );
    # second week of every year, on tuesday
    my $set = DateTime::Event::Recurrence-&gt;yearly( weeks =&gt; 2, days =&gt; 2 );
</pre>
<p>Week days can also be called by name, as is specified in RFC 2445 (iCal):</p>

<pre>  my $weekly_on_tuesday_set =
      DateTime::Event::Recurrence-&gt;weekly( days =&gt; 'tu' );
</pre>
<p>The &quot;days&quot; parameter defaults to &quot;the first day&quot;. See also the section on the &quot;week_start_day&quot; parameter.</p>

<pre>    # second full week of every month, on monday
    my $set = DateTime::Event::Recurrence-&gt;monthly( weeks =&gt; 2 );
    # second tuesday of every month
    my $set = DateTime::Event::Recurrence-&gt;monthly( weeks =&gt; 2, days =&gt; &quot;tu&quot;, week_start_day =&gt; &quot;1tu&quot; );
</pre> <h3>The &quot;interval&quot; and &quot;start&quot; Parameters</h3>
<p>The &quot;interval&quot; parameter represents how often the recurrence rule repeats.</p>
<p>The optional &quot;start&quot; parameter specifies where to start counting:</p>

<pre>    my $dt_start = DateTime-&gt;new( year =&gt; 2003, month =&gt; 6, day =&gt; 15 );
    my $set = DateTime::Event::Recurrence-&gt;daily
                  ( interval =&gt; 11,
                    hours    =&gt; 10,
                    minutes  =&gt; 30,
                    start    =&gt; $dt_start,
                  );
</pre>
<p>This specifies a recurrence that happens at 10:30 on the day specified by &quot;start =&gt; $dt&quot;, and then every 11 days <i>before and after</i> $dt. So we get a set like this:</p>

<pre>    ...
    2003-06-04T10:30:00,
    2003-06-15T10:30:00,
    2003-06-26T10:30:00,
    ...
</pre>
<p>In this case, the method is used to specify the unit, so &quot;daily()&quot; means that our unit is a day, and &quot;interval =&gt; 11&quot; specifies the quantity of our unit.</p>
<p>The &quot;start&quot; parameter should have no time zone.</p> <h3>The &quot;week_start_day&quot; Parameter</h3>
<p>The &quot;week_start_day&quot; represents how the 'first week' of a period is calculated:</p>
<p>&quot;mo&quot;, &quot;tu&quot;, &quot;we&quot;, &quot;th&quot;, &quot;fr&quot;, &quot;sa&quot;, &quot;su&quot; - The first week is one that starts on this week-day, and has <i>the most days</i> in this period. Works for &quot;weekly&quot; and &quot;yearly&quot; recurrences.</p>
<p>&quot;1mo&quot;, &quot;1tu&quot;, &quot;1we&quot;, &quot;1th&quot;, &quot;1fr&quot;, &quot;1sa&quot;, &quot;1su&quot; - The first week is one that starts on this week-day, and has <i>all days</i> in this period. This works for &quot;weekly()&quot;, &quot;monthly()&quot; and &quot;yearly()&quot; recurrences.</p>
<p>The &quot;week_start_day&quot; defaults to &quot;1mo&quot;, except in yearly (&quot;yearly()&quot;) recurrences which default to &quot;mo&quot;.</p> <h3>Time Zones</h3>
<p>Recurrences are created in the 'floating' time zone, as specified in the &quot;DateTime&quot; module.</p>
<p>If you want to specify a time zone for a recurrence, you can do this by calling &quot;set_time_zone()&quot; on the returned set:</p>

<pre>  my $daily = DateTime::Event::Recurrence-&gt;daily;
  $daily-&gt;set_time_zone( 'Europe/Berlin' );
</pre>
<p>You can also pass a &quot;DateTime.pm&quot; object with a time zone to the set's &quot;next()&quot; and &quot;previous()&quot; methods:</p>

<pre>  my $dt = DateTime-&gt;today( time_zone =&gt; 'Europe/Berlin' );
  my $next = $daily-&gt;next($dt);
</pre>
<p>A recurrence can be affected DST changes, so it would be possible to specify a recurrence that creates nonexistent datetimes. Because &quot;DateTime.pm&quot; throws an exception if asked to create a non-existent datetime, please be careful when setting a time zone for your recurrence.</p>
<p>It might be preferable to always use &quot;UTC&quot; for your sets, and then convert the returned object to the desired time zone.</p> <h3>Leap Seconds</h3>
<p>There are no leap seconds, because the recurrences are created in the 'floating' time zone.</p>
<p>The value 60 for seconds (the leap second) is ignored. If you <i>really</i> want the leap second, then specify the second as &quot;-1&quot;.</p> <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock fglock@gmail.com</p> <h2>CREDITS</h2>
<p>The API was developed with help from the people in the datetime@perl.org list.</p>
<p>Special thanks to Dave Rolsky, Ron Hill and Matt Sisk for being around with ideas.</p>
<p>If you can understand what this module does by reading the docs, you should thank Dave Rolsky. If you can't understand it, yell at him. He also helped removing weird idioms from the code.</p>
<p>Jerrad Pierce came with the idea to move &quot;interval&quot; from DateTime::Event::ICal to here.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>DateTime Web page at http://datetime.perl.org/</p>
<p>DateTime - date and time :)</p>
<p>DateTime::Set - for recurrence-set accessors docs. You can use DateTime::Set to specify recurrences using callback subroutines.</p>
<p>DateTime::Event::ICal - if you need more complex recurrences.</p>
<p>DateTime::SpanSet - sets of intervals, including recurring sets of intervals.</p>
