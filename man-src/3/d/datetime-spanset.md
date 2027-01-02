---
title: "DateTime::SpanSet(3)"
name: "datetime-spanset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-spanset/"
description: "DateTime::SpanSet – set of DateTime spans"
---

<p>DateTime::SpanSet – set of DateTime spans</p> <h2>SYNOPSIS</h2>
<pre><code>    $spanset = DateTime::SpanSet-&gt;from_spans( spans =&gt; [ $dt_span, $dt_span ] );
    $set = $spanset-&gt;union( $set2 );         # like "OR", "insert", "both"
    $set = $spanset-&gt;complement( $set2 );    # like "delete", "remove"
    $set = $spanset-&gt;intersection( $set2 );  # like "AND", "while"
    $set = $spanset-&gt;complement;             # like "NOT", "negate", "invert"
    if ( $spanset-&gt;intersects( $set2 ) ) { ...  # like "touches", "interferes"
    if ( $spanset-&gt;contains( $set2 ) ) { ...    # like "is-fully-inside"
    # data extraction 
    $date = $spanset-&gt;min;           # first date of the set
    $date = $spanset-&gt;max;           # last date of the set
    $iter = $spanset-&gt;iterator;
    while ( $dt = $iter-&gt;next ) {
        # $dt is a DateTime::Span
        print $dt-&gt;start-&gt;ymd;   # first date of span
        print $dt-&gt;end-&gt;ymd;     # last date of span
    };</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DateTime::SpanSet&quot; is a class that represents sets of datetime spans. An example would be a recurring meeting that occurs from 13:00-15:00 every Friday.</p>
<p>This is different from a &quot;DateTime::Set&quot;, which is made of individual datetime points as opposed to ranges.</p> <h2>METHODS</h2>
<ul> <li>from_spans <p>Creates a new span set from one or more &quot;DateTime::Span&quot; objects.</p>  <pre>   $spanset = DateTime::SpanSet-&gt;from_spans( spans =&gt; [ $dt_span ] );
    </pre> </li> <li>from_set_and_duration <p>Creates a new span set from one or more &quot;DateTime::Set&quot; objects and a duration.</p> <p>The duration can be a &quot;DateTime::Duration&quot; object, or the parameters to create a new &quot;DateTime::Duration&quot; object, such as &quot;days&quot;, &quot;months&quot;, etc.</p>  <pre>   $spanset =
       DateTime::SpanSet-&gt;from_set_and_duration
           ( set =&gt; $dt_set, days =&gt; 1 );
    </pre> </li> <li>from_sets <p>Creates a new span set from two &quot;DateTime::Set&quot; objects.</p> <p>One set defines the <i>starting dates</i>, and the other defines the <i>end</i> <i>dates</i>.</p>  <pre>   $spanset =
       DateTime::SpanSet-&gt;from_sets
           ( start_set =&gt; $dt_set1, end_set =&gt; $dt_set2 );
    </pre> <p>The spans have the starting date &quot;closed&quot;, and the end date &quot;open&quot;, like in &quot;[$dt1, $dt2)&quot;.</p> <p>If an end date comes without a starting date before it, then it defines a span like &quot;(-inf, $dt)&quot;.</p> <p>If a starting date comes without an end date after it, then it defines a span like &quot;[$dt, inf)&quot;.</p> </li> <li>empty_set <p>Creates a new empty set.</p> </li> <li>is_empty_set <p>Returns true is the set is empty; false otherwise.</p>  <pre>    print &quot;nothing&quot; if $set-&gt;is_empty_set;
    </pre> </li> <li>clone <p>This object method returns a replica of the given object.</p> </li> <li>set_time_zone( $tz ) <p>This method accepts either a time zone object or a string that can be passed as the &quot;name&quot; parameter to &quot;DateTime::TimeZone-&gt;new()&quot;. If the new time zone's offset is different from the old time zone, then the <i>local</i> time is adjusted accordingly.</p> <p>If the old time zone was a floating time zone, then no adjustments to the local time are made, except to account for leap seconds. If the new time zone is floating, then the <i>UTC</i> time is adjusted in order to leave the local time untouched.</p> </li> <li>start, min</li> <li>end, max <p>First or last dates in the set.</p> <p>It is possible that the return value from these methods may be a &quot;DateTime::Infinite::Future&quot; or a &quot;DateTime::Infinite::Past&quot; object.</p> <p>If the set ends &quot;before&quot; a date $dt, it returns $dt. Note that in this case $dt is not a set element - but it is a set boundary.</p> <p>These methods may return &quot;undef&quot; if the set is empty.</p> <p>These methods return just a <i>copy</i> of the actual boundary value. If you modify the result, the set will not be modified.</p> </li> <li>duration <p>The total size of the set, as a &quot;DateTime::Duration&quot; object.</p> <p>The duration may be infinite.</p> <p>Also available as &quot;size()&quot;.</p> </li> <li>span <p>The total span of the set, as a &quot;DateTime::Span&quot; object.</p> </li> <li>next  <pre>  my $span = $set-&gt;next( $dt );
    </pre> <p>This method is used to find the next span in the set, after a given datetime or span.</p> <p>The return value is a &quot;DateTime::Span&quot;, or &quot;undef&quot; if there is no matching span in the set.</p> </li> <li>previous  <pre>  my $span = $set-&gt;previous( $dt );
    </pre> <p>This method is used to find the previous span in the set, before a given datetime or span.</p> <p>The return value is a &quot;DateTime::Span&quot;, or &quot;undef&quot; if there is no matching span in the set.</p> </li> <li>current  <pre>  my $span = $set-&gt;current( $dt );
    </pre> <p>This method is used to find the &quot;current&quot; span in the set, that intersects a given datetime or span. If no current span is found, then the &quot;previous&quot; span is returned.</p> <p>The return value is a &quot;DateTime::SpanSet&quot;, or &quot;undef&quot; if there is no matching span in the set.</p> <p>If a span parameter is given, it may happen that &quot;current&quot; returns more than one span.</p> <p>See also: &quot;intersected_spans()&quot; method.</p> </li> <li>closest  <pre>  my $span = $set-&gt;closest( $dt );
    </pre> <p>This method is used to find the &quot;closest&quot; span in the set, given a datetime or span.</p> <p>The return value is a &quot;DateTime::SpanSet&quot;, or &quot;undef&quot; if the set is empty.</p> <p>If a span parameter is given, it may happen that &quot;closest&quot; returns more than one span.</p> </li> <li>as_list <p>Returns a list of &quot;DateTime::Span&quot; objects.</p>  <pre>  my @dt_span = $set-&gt;as_list( span =&gt; $span );
    </pre> <p>Just as with the &quot;iterator()&quot; method, the &quot;as_list()&quot; method can be limited by a span.</p> <p>Applying &quot;as_list()&quot; to a large recurring spanset is a very expensive operation, both in CPU time and in the memory used.</p> <p>For this reason, when &quot;as_list()&quot; operates on large recurrence sets, it will return at most approximately 200 spans. For larger sets, and for <i>infinite</i> sets, &quot;as_list()&quot; will return &quot;undef&quot;.</p> <p>Please note that this is explicitly not an empty list, since an empty list is a valid return value for empty sets!</p> <p>If you <i>really</i> need to extract spans from a large set, you can:</p> <p>- limit the set with a shorter span:</p>  <pre>    my @short_list = $large_set-&gt;as_list( span =&gt; $short_span );
    </pre> <p>- use an iterator:</p>  <pre>    my @large_list;
    my $iter = $large_set-&gt;iterator;
    push @large_list, $dt while $dt = $iter-&gt;next;
    </pre> </li> <li>union</li> <li>intersection</li> <li>complement <p>Set operations may be performed not only with &quot;DateTime::SpanSet&quot; objects, but also with &quot;DateTime&quot;, &quot;DateTime::Set&quot; and &quot;DateTime::Span&quot; objects. These set operations always return a &quot;DateTime::SpanSet&quot; object.</p>  <pre>    $set = $spanset-&gt;union( $set2 );         # like &quot;OR&quot;, &quot;insert&quot;, &quot;both&quot;
    $set = $spanset-&gt;complement( $set2 );    # like &quot;delete&quot;, &quot;remove&quot;
    $set = $spanset-&gt;intersection( $set2 );  # like &quot;AND&quot;, &quot;while&quot;
    $set = $spanset-&gt;complement;             # like &quot;NOT&quot;, &quot;negate&quot;, &quot;invert&quot;
    </pre> </li> <li>intersected_spans <p>This method can accept a &quot;DateTime&quot; list, a &quot;DateTime::Set&quot;, a &quot;DateTime::Span&quot;, or a &quot;DateTime::SpanSet&quot; object as an argument.</p>  <pre>    $set = $set1-&gt;intersected_spans( $set2 );
    </pre> <p>The method always returns a &quot;DateTime::SpanSet&quot; object, containing all spans that are intersected by the given set.</p> <p>Unlike the &quot;intersection&quot; method, the spans are not modified. See diagram below:</p>  <pre>               set1   [....]   [....]   [....]   [....]
               set2      [................]
       intersection      [.]   [....]   [.]
  intersected_spans   [....]   [....]   [....]
    </pre> </li> <li>intersects</li> <li>contains <p>These set functions return a boolean value.</p>  <pre>    if ( $spanset-&gt;intersects( $set2 ) ) { ...  # like &quot;touches&quot;, &quot;interferes&quot;
    if ( $spanset-&gt;contains( $dt ) ) { ...    # like &quot;is-fully-inside&quot;
    </pre> <p>These methods can accept a &quot;DateTime&quot;, &quot;DateTime::Set&quot;, &quot;DateTime::Span&quot;, or &quot;DateTime::SpanSet&quot; object as an argument.</p> <p><b>intersects()</b> returns 1 for true, and 0 for false. In a few cases the algorithm can't decide if the sets intersect at all, and <b>intersects()</b> will return &quot;undef&quot;.</p> </li> <li>iterator / next / previous <p>This method can be used to iterate over the spans in a set.</p>  <pre>    $iter = $spanset-&gt;iterator;
    while ( $dt = $iter-&gt;next ) {
        # $dt is a DateTime::Span
        print $dt-&gt;min-&gt;ymd;   # first date of span
        print $dt-&gt;max-&gt;ymd;   # last date of span
    }
    </pre> <p>The boundaries of the iterator can be limited by passing it a &quot;span&quot; parameter. This should be a &quot;DateTime::Span&quot; object which delimits the iterator's boundaries. Optionally, instead of passing an object, you can pass any parameters that would work for one of the &quot;DateTime::Span&quot; class's constructors, and an object will be created for you.</p> <p>Obviously, if the span you specify does is not restricted both at the start and end, then your iterator may iterate forever, depending on the nature of your set. User beware!</p> <p>The &quot;next()&quot; or &quot;previous()&quot; methods will return &quot;undef&quot; when there are no more spans in the iterator.</p> </li> <li>start_set</li> <li>end_set <p>These methods do the inverse of the &quot;from_sets&quot; method:</p> <p>&quot;start_set&quot; retrieves a DateTime::Set with the start datetime of each span.</p> <p>&quot;end_set&quot; retrieves a DateTime::Set with the end datetime of each span.</p> </li> <li>map ( sub { ... } )  <pre>    # example: enlarge the spans
    $set = $set2-&gt;map( 
        sub {
            my $start = $_-&gt;start;
            my $end = $_-&gt;end;
            return DateTime::Span-&gt;from_datetimes(
                start =&gt; $start,
                before =&gt; $end,
            );
        }
    );
    </pre> <p>This method is the &quot;set&quot; version of Perl &quot;map&quot;.</p> <p>It evaluates a subroutine for each element of the set (locally setting &quot;$_&quot; to each DateTime::Span) and returns the set composed of the results of each such evaluation.</p> <p>Like Perl &quot;map&quot;, each element of the set may produce zero, one, or more elements in the returned value.</p> <p>Unlike Perl &quot;map&quot;, changing &quot;$_&quot; does not change the original set. This means that calling map in void context has no effect.</p> <p>The callback subroutine may not be called immediately. Don't count on subroutine side-effects. For example, a &quot;print&quot; inside the subroutine may happen later than you expect.</p> <p>The callback return value is expected to be within the span of the &quot;previous&quot; and the &quot;next&quot; element in the original set.</p> <p>For example: given the set &quot;[ 2001, 2010, 2015 ]&quot;, the callback result for the value 2010 is expected to be within the span &quot;[ 2001 .. 2015 ]&quot;.</p> </li> <li>grep ( sub { ... } )  <pre>    # example: filter out all spans happening today
    my $today = DateTime-&gt;today;
    $set = $set2-&gt;grep( 
        sub {
            return ( ! $_-&gt;contains( $today ) );
        }
    );
    </pre> <p>This method is the &quot;set&quot; version of Perl &quot;grep&quot;.</p> <p>It evaluates a subroutine for each element of the set (locally setting &quot;$_&quot; to each DateTime::Span) and returns the set consisting of those elements for which the expression evaluated to true.</p> <p>Unlike Perl &quot;grep&quot;, changing &quot;$_&quot; does not change the original set. This means that calling grep in void context has no effect.</p> <p>Changing &quot;$_&quot; does change the resulting set.</p> <p>The callback subroutine may not be called immediately. Don't count on subroutine side-effects. For example, a &quot;print&quot; inside the subroutine may happen later than you expect.</p> </li> <li>iterate <p><i>Internal method - use &quot;map&quot; or &quot;grep&quot; instead.</i></p> <p>This function apply a callback subroutine to all elements of a set and returns the resulting set.</p> <p>The parameter $_[0] to the callback subroutine is a &quot;DateTime::Span&quot; object.</p> <p>If the callback returns &quot;undef&quot;, the datetime is removed from the set:</p>  <pre>    sub remove_sundays {
        $_[0] unless $_[0]-&gt;start-&gt;day_of_week == 7;
    }
    </pre> <p>The callback return value is expected to be within the span of the &quot;previous&quot; and the &quot;next&quot; element in the original set.</p> <p>For example: given the set &quot;[ 2001, 2010, 2015 ]&quot;, the callback result for the value 2010 is expected to be within the span &quot;[ 2001 .. 2015 ]&quot;.</p> <p>The callback subroutine may not be called immediately. Don't count on subroutine side-effects. For example, a &quot;print&quot; inside the subroutine may happen later than you expect.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support is offered through the &quot;datetime@perl.org&quot; mailing list.</p>
<p>Please report bugs using rt.cpan.org</p> <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock &lt;fglock@gmail.com&gt;</p>
<p>The API was developed together with Dave Rolsky and the DateTime Community.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can distribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Set::Infinite</p>
<p>For details on the Perl DateTime Suite project please see &lt;http://datetime.perl.org&gt;.</p>
