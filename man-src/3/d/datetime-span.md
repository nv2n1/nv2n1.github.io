---
title: "DateTime::Span(3)"
name: "datetime-span"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-span/"
description: "DateTime::Span – Datetime spans"
---

<p>DateTime::Span – Datetime spans</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;
    use DateTime::Span;
    $date1 = DateTime-&gt;new( year =&gt; 2002, month =&gt; 3, day =&gt; 11 );
    $date2 = DateTime-&gt;new( year =&gt; 2003, month =&gt; 4, day =&gt; 12 );
    $set2 = DateTime::Span-&gt;from_datetimes( start =&gt; $date1, end =&gt; $date2 );
    #  set2 = 2002-03-11 until 2003-04-12
    $set = $set1-&gt;union( $set2 );         # like "OR", "insert", "both"
    $set = $set1-&gt;complement( $set2 );    # like "delete", "remove"
    $set = $set1-&gt;intersection( $set2 );  # like "AND", "while"
    $set = $set1-&gt;complement;             # like "NOT", "negate", "invert"
    if ( $set1-&gt;intersects( $set2 ) ) { ...  # like "touches", "interferes"
    if ( $set1-&gt;contains( $set2 ) ) { ...    # like "is-fully-inside"
    # data extraction 
    $date = $set1-&gt;start;           # first date of the span
    $date = $set1-&gt;end;             # last date of the span</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DateTime::Span&quot; is a module for handling datetime spans, otherwise known as ranges or periods (&quot;from X to Y, inclusive of all datetimes in between&quot;).</p>
<p>This is different from a &quot;DateTime::Set&quot;, which is made of individual datetime points as opposed to a range. There is also a module &quot;DateTime::SpanSet&quot; to handle sets of spans.</p> <h2>METHODS</h2>
<ul> <li>from_datetimes <p>Creates a new span based on a starting and ending datetime.</p> <p>A 'closed' span includes its end-dates:</p>  <pre>   $span = DateTime::Span-&gt;from_datetimes( start =&gt; $dt1, end =&gt; $dt2 );
    </pre> <p>An 'open' span does not include its end-dates:</p>  <pre>   $span = DateTime::Span-&gt;from_datetimes( after =&gt; $dt1, before =&gt; $dt2 );
    </pre> <p>A 'semi-open' span includes one of its end-dates:</p>  <pre>   $span = DateTime::Span-&gt;from_datetimes( start =&gt; $dt1, before =&gt; $dt2 );
   $span = DateTime::Span-&gt;from_datetimes( after =&gt; $dt1, end =&gt; $dt2 );
    </pre> <p>A span might have just a starting date, or just an ending date. These spans end, or start, in an imaginary 'forever' date:</p>  <pre>   $span = DateTime::Span-&gt;from_datetimes( start =&gt; $dt1 );
   $span = DateTime::Span-&gt;from_datetimes( end =&gt; $dt2 );
   $span = DateTime::Span-&gt;from_datetimes( after =&gt; $dt1 );
   $span = DateTime::Span-&gt;from_datetimes( before =&gt; $dt2 );
    </pre> <p>You cannot give both a &quot;start&quot; and &quot;after&quot; argument, nor can you give both an &quot;end&quot; and &quot;before&quot; argument. Either of these conditions will cause the &quot;from_datetimes()&quot; method to die.</p> <p>To summarize, a datetime passed as either &quot;start&quot; or &quot;end&quot; is included in the span. A datetime passed as either &quot;after&quot; or &quot;before&quot; is excluded from the span.</p> </li> <li>from_datetime_and_duration <p>Creates a new span.</p>  <pre>   $span = DateTime::Span-&gt;from_datetime_and_duration( 
       start =&gt; $dt1, duration =&gt; $dt_dur1 );
   $span = DateTime::Span-&gt;from_datetime_and_duration( 
       after =&gt; $dt1, hours =&gt; 12 );
    </pre> <p>The new &quot;end of the set&quot; is <i>open</i> by default.</p> </li> <li>clone <p>This object method returns a replica of the given object.</p> </li> <li>set_time_zone( $tz ) <p>This method accepts either a time zone object or a string that can be passed as the &quot;name&quot; parameter to &quot;DateTime::TimeZone-&gt;new()&quot;. If the new time zone's offset is different from the old time zone, then the <i>local</i> time is adjusted accordingly.</p> <p>If the old time zone was a floating time zone, then no adjustments to the local time are made, except to account for leap seconds. If the new time zone is floating, then the <i>UTC</i> time is adjusted in order to leave the local time untouched.</p> </li> <li>duration <p>The total size of the set, as a &quot;DateTime::Duration&quot; object, or as a scalar containing infinity.</p> <p>Also available as &quot;size()&quot;.</p> </li> <li>start, min</li> <li>end, max <p>First or last dates in the span.</p> <p>It is possible that the return value from these methods may be a &quot;DateTime::Infinite::Future&quot; or a &quot;DateTime::Infinite::Past&quot;xs object.</p> <p>If the set ends &quot;before&quot; a date $dt, it returns $dt. Note that in this case $dt is not a set element - but it is a set boundary.</p> <p>These methods return just a <i>copy</i> of the actual boundary value. If you modify the result, the set will not be modified.</p> </li> <li>start_is_closed</li> <li>end_is_closed <p>Returns true if the first or last dates belong to the span ( start &lt;= x &lt;= end ).</p> </li> <li>start_is_open</li> <li>end_is_open <p>Returns true if the first or last dates are excluded from the span ( start &lt; x &lt; end ).</p> </li> <li>union</li> <li>intersection</li> <li>complement <p>Set operations may be performed not only with &quot;DateTime::Span&quot; objects, but also with &quot;DateTime::Set&quot; and &quot;DateTime::SpanSet&quot; objects. These set operations always return a &quot;DateTime::SpanSet&quot; object.</p>  <pre>    $set = $span-&gt;union( $set2 );         # like &quot;OR&quot;, &quot;insert&quot;, &quot;both&quot;
    $set = $span-&gt;complement( $set2 );    # like &quot;delete&quot;, &quot;remove&quot;
    $set = $span-&gt;intersection( $set2 );  # like &quot;AND&quot;, &quot;while&quot;
    $set = $span-&gt;complement;             # like &quot;NOT&quot;, &quot;negate&quot;, &quot;invert&quot;
    </pre> </li> <li>intersects</li> <li>contains <p>These set functions return a boolean value.</p>  <pre>    if ( $span-&gt;intersects( $set2 ) ) { ...  # like &quot;touches&quot;, &quot;interferes&quot;
    if ( $span-&gt;contains( $dt ) ) { ...    # like &quot;is-fully-inside&quot;
    </pre> <p>These methods can accept a &quot;DateTime&quot;, &quot;DateTime::Set&quot;, &quot;DateTime::Span&quot;, or &quot;DateTime::SpanSet&quot; object as an argument.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support is offered through the &quot;datetime@perl.org&quot; mailing list.</p>
<p>Please report bugs using rt.cpan.org</p> <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock &lt;fglock@gmail.com&gt;</p>
<p>The API was developed together with Dave Rolsky and the DateTime Community.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can distribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Set::Infinite</p>
<p>For details on the Perl DateTime Suite project please see &lt;http://datetime.perl.org&gt;.</p>
