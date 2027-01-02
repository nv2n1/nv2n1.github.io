---
title: "DateTime::Set(3)"
name: "datetime-set"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-set/"
description: "DateTime::Set – Datetime sets and set math"
---

<p>DateTime::Set – Datetime sets and set math</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;
    use DateTime::Set;
    $date1 = DateTime-&gt;new( year =&gt; 2002, month =&gt; 3, day =&gt; 11 );
    $set1 = DateTime::Set-&gt;from_datetimes( dates =&gt; [ $date1 ] );
    #  set1 = 2002-03-11
    $date2 = DateTime-&gt;new( year =&gt; 2003, month =&gt; 4, day =&gt; 12 );
    $set2 = DateTime::Set-&gt;from_datetimes( dates =&gt; [ $date1, $date2 ] );
    #  set2 = 2002-03-11, and 2003-04-12
    $date3 = DateTime-&gt;new( year =&gt; 2003, month =&gt; 4, day =&gt; 1 );
    print $set2-&gt;next( $date3 )-&gt;ymd;      # 2003-04-12
    print $set2-&gt;previous( $date3 )-&gt;ymd;  # 2002-03-11
    print $set2-&gt;current( $date3 )-&gt;ymd;   # 2002-03-11
    print $set2-&gt;closest( $date3 )-&gt;ymd;   # 2003-04-12
    # a 'monthly' recurrence:
    $set = DateTime::Set-&gt;from_recurrence( 
        recurrence =&gt; sub {
            return $_[0] if $_[0]-&gt;is_infinite;
            return $_[0]-&gt;truncate( to =&gt; 'month' )-&gt;add( months =&gt; 1 )
        },
        span =&gt; $date_span1,    # optional span
    );
    $set = $set1-&gt;union( $set2 );         # like "OR", "insert", "both"
    $set = $set1-&gt;complement( $set2 );    # like "delete", "remove"
    $set = $set1-&gt;intersection( $set2 );  # like "AND", "while"
    $set = $set1-&gt;complement;             # like "NOT", "negate", "invert"
    if ( $set1-&gt;intersects( $set2 ) ) { ...  # like "touches", "interferes"
    if ( $set1-&gt;contains( $set2 ) ) { ...    # like "is-fully-inside"
    # data extraction 
    $date = $set1-&gt;min;           # first date of the set
    $date = $set1-&gt;max;           # last date of the set
    $iter = $set1-&gt;iterator;
    while ( $dt = $iter-&gt;next ) {
        print $dt-&gt;ymd;
    };</code></pre><h2>DESCRIPTION</h2>
<p>DateTime::Set is a module for datetime sets. It can be used to handle two different types of sets.</p>
<p>The first is a fixed set of predefined datetime objects. For example, if we wanted to create a set of datetimes containing the birthdays of people in our family for the current year.</p>
<p>The second type of set that it can handle is one based on a recurrence, such as &quot;every Wednesday&quot;, or &quot;noon on the 15th day of every month&quot;. This type of set can have fixed starting and ending datetimes, but neither is required. So our &quot;every Wednesday set&quot; could be &quot;every Wednesday from the beginning of time until the end of time&quot;, or &quot;every Wednesday after 2003-03-05 until the end of time&quot;, or &quot;every Wednesday between 2003-03-05 and 2004-01-07&quot;.</p>
<p>This module also supports set math operations, so you do things like create a new set from the union or difference of two sets, check whether a datetime is a member of a given set, etc.</p>
<p>This is different from a &quot;DateTime::Span&quot;, which handles a continuous range as opposed to individual datetime points. There is also a module &quot;DateTime::SpanSet&quot; to handle sets of spans.</p> <h2>METHODS</h2>
<ul> <li>from_datetimes <p>Creates a new set from a list of datetimes.</p>  <pre>   $dates = DateTime::Set-&gt;from_datetimes( dates =&gt; [ $dt1, $dt2, $dt3 ] );
    </pre> <p>The datetimes can be objects from class &quot;DateTime&quot;, or from a &quot;DateTime::Calendar::*&quot; class.</p> <p>&quot;DateTime::Infinite::*&quot; objects are not valid set members.</p> </li> <li>from_recurrence <p>Creates a new set specified via a &quot;recurrence&quot; callback.</p>  <pre>    $months = DateTime::Set-&gt;from_recurrence( 
        span =&gt; $dt_span_this_year,    # optional span
        recurrence =&gt; sub { 
            return $_[0]-&gt;truncate( to =&gt; 'month' )-&gt;add( months =&gt; 1 ) 
        }, 
    );
    </pre> <p>The &quot;span&quot; parameter is optional. It must be a &quot;DateTime::Span&quot; object.</p> <p>The span can also be specified using &quot;start&quot; / &quot;after&quot; and &quot;end&quot; / &quot;before&quot; parameters, as in the &quot;DateTime::Span&quot; constructor. In this case, if there is a &quot;span&quot; parameter it will be ignored.</p>  <pre>    $months = DateTime::Set-&gt;from_recurrence(
        after =&gt; $dt_now,
        recurrence =&gt; sub {
            return $_[0]-&gt;truncate( to =&gt; 'month' )-&gt;add( months =&gt; 1 );
        },
    );
    </pre> <p>The recurrence function will be passed a single parameter, a datetime object. The parameter can be an object from class &quot;DateTime&quot;, or from one of the &quot;DateTime::Calendar::*&quot; classes. The parameter can also be a &quot;DateTime::Infinite::Future&quot; or a &quot;DateTime::Infinite::Past&quot; object.</p> <p>The recurrence must return the <i>next</i> event after that object. There is no guarantee as to what the returned object will be set to, only that it will be greater than the object passed to the recurrence.</p> <p>If there are no more datetimes after the given parameter, then the recurrence function should return &quot;DateTime::Infinite::Future&quot;.</p> <p>It is ok to modify the parameter $_[0] inside the recurrence function. There are no side-effects.</p> <p>For example, if you wanted a recurrence that generated datetimes in increments of 30 seconds, it would look like this:</p>  <pre>  sub every_30_seconds {
      my $dt = shift;
      if ( $dt-&gt;second &lt; 30 ) {
          return $dt-&gt;truncate( to =&gt; 'minute' )-&gt;add( seconds =&gt; 30 );
      } else {
          return $dt-&gt;truncate( to =&gt; 'minute' )-&gt;add( minutes =&gt; 1 );
      }
  }
    </pre> <p>Note that this recurrence takes leap seconds into account. Consider using &quot;truncate()&quot; in this manner to avoid complicated arithmetic problems!</p> <p>It is also possible to create a recurrence by specifying either or both of 'next' and 'previous' callbacks.</p> <p>The callbacks can return &quot;DateTime::Infinite::Future&quot; and &quot;DateTime::Infinite::Past&quot; objects, in order to define <i>bounded</i> <i>recurrences</i>. In this case, both 'next' and 'previous' callbacks must be defined:</p>  <pre>    # &quot;monthly from $dt until forever&quot;
    my $months = DateTime::Set-&gt;from_recurrence(
        next =&gt; sub {
            return $dt if $_[0] &lt; $dt;
            $_[0]-&gt;truncate( to =&gt; 'month' );
            $_[0]-&gt;add( months =&gt; 1 );
            return $_[0];
        },
        previous =&gt; sub {
            my $param = $_[0]-&gt;clone;
            $_[0]-&gt;truncate( to =&gt; 'month' );
            $_[0]-&gt;subtract( months =&gt; 1 ) if $_[0] == $param;
            return $_[0] if $_[0] &gt;= $dt;
            return DateTime::Infinite::Past-&gt;new;
        },
    );
    </pre> <p>Bounded recurrences are easier to write using &quot;span&quot; parameters. See above.</p> <p>See also &quot;DateTime::Event::Recurrence&quot; and the other &quot;DateTime::Event::*&quot; factory modules for generating specialized recurrences, such as sunrise and sunset times, and holidays.</p> </li> <li>empty_set <p>Creates a new empty set.</p>  <pre>    $set = DateTime::Set-&gt;empty_set;
    print &quot;empty set&quot; unless defined $set-&gt;max;
    </pre> </li> <li>is_empty_set <p>Returns true is the set is empty; false otherwise.</p>  <pre>    print &quot;nothing&quot; if $set-&gt;is_empty_set;
    </pre> </li> <li>clone <p>This object method returns a replica of the given object.</p> <p>&quot;clone&quot; is useful if you want to apply a transformation to a set, but you want to keep the previous value:</p>  <pre>    $set2 = $set1-&gt;clone;
    $set2-&gt;add_duration( year =&gt; 1 );  # $set1 is unaltered
    </pre> </li> <li>add_duration( $duration ) <p>This method adds the specified duration to every element of the set.</p>  <pre>    $dt_dur = new DateTime::Duration( year =&gt; 1 );
    $set-&gt;add_duration( $dt_dur );
    </pre> <p>The original set is modified. If you want to keep the old values use:</p>  <pre>    $new_set = $set-&gt;clone-&gt;add_duration( $dt_dur );
    </pre> </li> <li>add <p>This method is syntactic sugar around the &quot;add_duration()&quot; method.</p>  <pre>    $meetings_2004 = $meetings_2003-&gt;clone-&gt;add( years =&gt; 1 );
    </pre> </li> <li>subtract_duration( $duration_object ) <p>When given a &quot;DateTime::Duration&quot; object, this method simply calls &quot;invert()&quot; on that object and passes that new duration to the &quot;add_duration&quot; method.</p> </li> <li>subtract( DateTime::Duration-&gt;new parameters ) <p>Like &quot;add()&quot;, this is syntactic sugar for the &quot;subtract_duration()&quot; method.</p> </li> <li>set_time_zone( $tz ) <p>This method will attempt to apply the &quot;set_time_zone&quot; method to every datetime in the set.</p> </li> <li>set( locale =&gt; .. ) <p>This method can be used to change the &quot;locale&quot; of a datetime set.</p> </li> <li>start, min</li> <li>end, max <p>The first and last &quot;DateTime&quot; in the set.</p> <p>These methods may return &quot;undef&quot; if the set is empty.</p> <p>It is also possible that these methods may return a &quot;DateTime::Infinite::Past&quot; or &quot;DateTime::Infinite::Future&quot; object.</p> <p>These methods return just a <i>copy</i> of the actual value. If you modify the result, the set will not be modified.</p> </li> <li>span <p>Returns the total span of the set, as a &quot;DateTime::Span&quot; object.</p> </li> <li>iterator / next / previous <p>These methods can be used to iterate over the datetimes in a set.</p>  <pre>    $iter = $set1-&gt;iterator;
    while ( $dt = $iter-&gt;next ) {
        print $dt-&gt;ymd;
    }
    # iterate backwards
    $iter = $set1-&gt;iterator;
    while ( $dt = $iter-&gt;previous ) {
        print $dt-&gt;ymd;
    }
    </pre> <p>The boundaries of the iterator can be limited by passing it a &quot;span&quot; parameter. This should be a &quot;DateTime::Span&quot; object which delimits the iterator's boundaries. Optionally, instead of passing an object, you can pass any parameters that would work for one of the &quot;DateTime::Span&quot; class's constructors, and an object will be created for you.</p> <p>Obviously, if the span you specify is not restricted both at the start and end, then your iterator may iterate forever, depending on the nature of your set. User beware!</p> <p>The &quot;next()&quot; or &quot;previous()&quot; method will return &quot;undef&quot; when there are no more datetimes in the iterator.</p> </li> <li>as_list <p>Returns the set elements as a list of &quot;DateTime&quot; objects. Just as with the &quot;iterator()&quot; method, the &quot;as_list()&quot; method can be limited by a span.</p>  <pre>  my @dt = $set-&gt;as_list( span =&gt; $span );
    </pre> <p>Applying &quot;as_list()&quot; to a large recurrence set is a very expensive operation, both in CPU time and in the memory used. If you <i>really</i> need to extract elements from a large set, you can limit the set with a shorter span:</p>  <pre>    my @short_list = $large_set-&gt;as_list( span =&gt; $short_span );
    </pre> <p>For <i>infinite</i> sets, &quot;as_list()&quot; will return &quot;undef&quot;. Please note that this is explicitly not an empty list, since an empty list is a valid return value for empty sets!</p> </li> <li>count <p>Returns a count of &quot;DateTime&quot; objects in the set. Just as with the &quot;iterator()&quot; method, the &quot;count()&quot; method can be limited by a span.</p>  <pre>  defined( my $n = $set-&gt;count) or die &quot;can't count&quot;;
  my $n = $set-&gt;count( span =&gt; $span );
  die &quot;can't count&quot; unless defined $n;
    </pre> <p>Applying &quot;count()&quot; to a large recurrence set is a very expensive operation, both in CPU time and in the memory used. If you <i>really</i> need to count elements from a large set, you can limit the set with a shorter span:</p>  <pre>    my $count = $large_set-&gt;count( span =&gt; $short_span );
    </pre> <p>For <i>infinite</i> sets, &quot;count()&quot; will return &quot;undef&quot;. Please note that this is explicitly not a scalar zero, since a zero count is a valid return value for empty sets!</p> </li> <li>union</li> <li>intersection</li> <li>complement <p>These set operation methods can accept a &quot;DateTime&quot; list, a &quot;DateTime::Set&quot;, a &quot;DateTime::Span&quot;, or a &quot;DateTime::SpanSet&quot; object as an argument.</p>  <pre>    $set = $set1-&gt;union( $set2 );         # like &quot;OR&quot;, &quot;insert&quot;, &quot;both&quot;
    $set = $set1-&gt;complement( $set2 );    # like &quot;delete&quot;, &quot;remove&quot;
    $set = $set1-&gt;intersection( $set2 );  # like &quot;AND&quot;, &quot;while&quot;
    $set = $set1-&gt;complement;             # like &quot;NOT&quot;, &quot;negate&quot;, &quot;invert&quot;
    </pre> <p>The &quot;union&quot; of a &quot;DateTime::Set&quot; with a &quot;DateTime::Span&quot; or a &quot;DateTime::SpanSet&quot; object returns a &quot;DateTime::SpanSet&quot; object.</p> <p>If &quot;complement&quot; is called without any arguments, then the result is a &quot;DateTime::SpanSet&quot; object representing the spans between each of the set's elements. If complement is given an argument, then the return value is a &quot;DateTime::Set&quot; object representing the <i>set difference</i> between the sets.</p> <p>All other operations will always return a &quot;DateTime::Set&quot;.</p> </li> <li>intersects</li> <li>contains <p>These set operations result in a boolean value.</p>  <pre>    if ( $set1-&gt;intersects( $set2 ) ) { ...  # like &quot;touches&quot;, &quot;interferes&quot;
    if ( $set1-&gt;contains( $dt ) ) { ...    # like &quot;is-fully-inside&quot;
    </pre> <p>These methods can accept a &quot;DateTime&quot; list, a &quot;DateTime::Set&quot;, a &quot;DateTime::Span&quot;, or a &quot;DateTime::SpanSet&quot; object as an argument.</p> <p><b>intersects()</b> returns 1 for true, and 0 for false. In a few cases the algorithm can't decide if the sets intersect at all, and <b>intersects()</b> will return &quot;undef&quot;.</p> </li> <li>previous</li> <li>next</li> <li>current</li> <li>closest  <pre>  my $dt = $set-&gt;next( $dt );
  my $dt = $set-&gt;previous( $dt );
  my $dt = $set-&gt;current( $dt );
  my $dt = $set-&gt;closest( $dt );
    </pre> <p>These methods are used to find a set member relative to a given datetime.</p> <p>The &quot;current()&quot; method returns $dt if $dt is an event, otherwise it returns the previous event.</p> <p>The &quot;closest()&quot; method returns $dt if $dt is an event, otherwise it returns the closest event (previous or next).</p> <p>All of these methods may return &quot;undef&quot; if there is no matching datetime in the set.</p> <p>These methods will try to set the returned value to the same time zone as the argument, unless the argument has a 'floating' time zone.</p> </li> <li>map ( sub { ... } )  <pre>    # example: remove the hour:minute:second information
    $set = $set2-&gt;map( 
        sub {
            return $_-&gt;truncate( to =&gt; day );
        }
    );
    # example: postpone or antecipate events which 
    #          match datetimes within another set
    $set = $set2-&gt;map(
        sub {
            return $_-&gt;add( days =&gt; 1 ) while $holidays-&gt;contains( $_ );
        }
    );
    </pre> <p>This method is the &quot;set&quot; version of Perl &quot;map&quot;.</p> <p>It evaluates a subroutine for each element of the set (locally setting &quot;$_&quot; to each datetime) and returns the set composed of the results of each such evaluation.</p> <p>Like Perl &quot;map&quot;, each element of the set may produce zero, one, or more elements in the returned value.</p> <p>Unlike Perl &quot;map&quot;, changing &quot;$_&quot; does not change the original set. This means that calling map in void context has no effect.</p> <p>The callback subroutine may be called later in the program, due to lazy evaluation. So don't count on subroutine side-effects. For example, a &quot;print&quot; inside the subroutine may happen later than you expect.</p> <p>The callback return value is expected to be within the span of the &quot;previous&quot; and the &quot;next&quot; element in the original set. This is a limitation of the backtracking algorithm used in the &quot;Set::Infinite&quot; library.</p> <p>For example: given the set &quot;[ 2001, 2010, 2015 ]&quot;, the callback result for the value 2010 is expected to be within the span &quot;[ 2001 .. 2015 ]&quot;.</p> </li> <li>grep ( sub { ... } )  <pre>    # example: filter out any sundays
    $set = $set2-&gt;grep( 
        sub {
            return ( $_-&gt;day_of_week != 7 );
        }
    );
    </pre> <p>This method is the &quot;set&quot; version of Perl &quot;grep&quot;.</p> <p>It evaluates a subroutine for each element of the set (locally setting &quot;$_&quot; to each datetime) and returns the set consisting of those elements for which the expression evaluated to true.</p> <p>Unlike Perl &quot;grep&quot;, changing &quot;$_&quot; does not change the original set. This means that calling grep in void context has no effect.</p> <p>Changing &quot;$_&quot; does change the resulting set.</p> <p>The callback subroutine may be called later in the program, due to lazy evaluation. So don't count on subroutine side-effects. For example, a &quot;print&quot; inside the subroutine may happen later than you expect.</p> </li> <li>iterate ( sub { ... } ) <p><i>deprecated method - please use &quot;map&quot; or &quot;grep&quot; instead.</i></p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support is offered through the &quot;datetime@perl.org&quot; mailing list.</p>
<p>Please report bugs using rt.cpan.org</p> <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock &lt;fglock@gmail.com&gt;</p>
<p>The API was developed together with Dave Rolsky and the DateTime Community.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can distribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Set::Infinite</p>
<p>For details on the Perl DateTime Suite project please see &lt;http://datetime.perl.org&gt;.</p>
