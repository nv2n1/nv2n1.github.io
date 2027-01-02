---
title: "Badger::Timestamp(3)"
name: "badger-timestamp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-timestamp/"
description: "Badger::Timestamp – object representation of a timestamp"
---

<p>Badger::Timestamp – object representation of a timestamp</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Timestamp;
    # timestamp defaults to date/time now
    my $stamp = Badger::Timestamp-&gt;new();
    my $stamp = Badger::Timestamp-&gt;now();   # alias to new()
    # construct from seconds since epoch
    my $stamp = Badger::Timestamp-&gt;new($epoch_seconds);
    # or from ISO-8601 timestamp (or similar)
    my $stamp = Badger::Timestamp-&gt;new('2006-03-19 04:20:42');
    # or from individual arguments
    my $stamp = Badger::Timestamp-&gt;new(
        year    =&gt; 2006,
        month   =&gt; 3,
        day     =&gt; 19
        hours   =&gt; 4
        minutes =&gt; 20
        seconds =&gt; 42
    );
    # overloaded stringification operator calls timestamp() method
    print $stamp-&gt;timestamp;                # 2006-03-19 04:20:42
    print $stamp;                           # 2006-03-19 04:20:42
    # format using strftime()
    print $stamp-&gt;format('%d-%b-%y');
    # methods to access parts of date and time - in both singular
    # (month, year, etc) and plural (months, years, etc) forms
    print $stamp-&gt;date;                     # 2006-03-19
    print $stamp-&gt;year;                     # 2006
    print $stamp-&gt;month;                    # 03
    print $stamp-&gt;day;                      # 19
    print $stamp-&gt;time;                     # 04:20:42
    print $stamp-&gt;hours;                    # 04
    print $stamp-&gt;minutes;                  # 20
    print $stamp-&gt;seconds;                  # 42
    # update parts of date/time
    $stamp-&gt;year(2007);
    print $stamp;                           # 2007-03-19 04:20:42
    # adjust date/time
    $stamp-&gt;adjust( months =&gt; 3  );         # 3 months time
    $stamp-&gt;adjust( days   =&gt; 60 );         # 60 days time
    $stamp-&gt;adjust( hours  =&gt; -3 );         # 3 hours ago
    # comparisons
    $stamp-&gt;compare($epoch_seconds);        # returns -1/0/1
    $stamp-&gt;compare($timestamp_string);
    $stamp-&gt;compare($timestamp_object);
    $stamp-&gt;compare( year =&gt; 2006, month =&gt; 03, ...etc... );
    $stamp-&gt;compare($hash_ref_of_named_params);
    $stamp-&gt;before($any_of_the_above);      # returns 1/0
    $stamp-&gt;after($any_of_the_above);       # returns 1/0</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a small and simple object for representing a moment in time. Its scope is intentionally limited to the kind of applications that require very basic date and time functionality with minimal overhead. A typical example would be a CGI script or library generating a timestamp for a cookie, printing out a &quot;last modified&quot; date at the bottom of a web page, or adding a time stamp to a log file message without having the remember the right incantation to pass to strftime().</p>
<p>For any non-trivial date manipulation you should almost certainly be using the most excellent DateTime modules instead.</p>
<p>The goals of this implementation are:</p>
<ul> <li>To provide an OO wrapper of convenience around the core date and time functions and modules (time(), localtime(), strftime(), etc).</li> <li>To parse timestamps in ISO-8601 format (and formats sufficiently similar to it), such as those used to store timestamps in databases. e.g. 2009-04-20T04:20:00.</li> <li>To grok epoch times (seconds since lst January 1970) such as those used for file modification times.</li> <li>To perform basic date manipulation, e.g adding or subtracting days, months, years, etc., such as you might want to do when constructing expiry dates for web content, cookies, etc.</li> <li>To perform simple date comparisons, e.g. so that you can see if one of the previously mentioned expiry dates has lapsed.</li>
</ul>
<p>The module is derived from the Template Toolkit date plugin. It was moved out into stand-alone module in 2006 for use in various commercial projects. It was made fully generic and moved into the Badger fold in January 2009.</p>
<p>Please note that this documentation may be incorrect or incomplete in places.</p> <h2>EXPORTABLE SUBROUTINES</h2> <h3>TS / TIMESTAMP</h3>
<p>These are shortcut aliases to &quot;Badger::Timestamp&quot;.</p>

<pre>    use Badger::Timestamp 'TS';
    my $ts = TS-&gt;new();         # same as Badger::Timestamp-&gt;new();
</pre> <h3><b>Timestamp()</b></h3>
<p>This subroutine returns the name of the &quot;Badger::Timestamp&quot; class when called without arguments. Thus it can be used as an alias for &quot;Badger::Timestamp&quot; as per TS.</p>

<pre>    use Badger::Timestamp 'Timestamp';
    my $ts = Timestamp-&gt;new();  # same as Badger::Timestamp-&gt;new();
</pre>
<p>When called with arguments, it creates a new &quot;Badger::Timestamp&quot; object.</p>

<pre>    my $ts = Timestamp($date);  # same as Badger::Timestamp-&gt;new($date);
</pre> <h3><b>Now()</b></h3>
<p>Returns a &quot;Badger::Timestamp&quot; for the current time.</p> <h2>METHODS</h2> <h3>new($timestamp)</h3>
<p>Constructor method to create a new &quot;Badger::Timestamp&quot; object from a timestamp string or seconds since the epoch.</p>
<p>The timestamp should be specified as a date and time separated by a single space or upper case &quot;T&quot;. The date should contain 4 digits for the year and two for each of the month and day separated by any non-numerical characters. The time is comprised of two digits for each of the hours, minutes and seconds, also separated by any non-numerical characters.</p>

<pre>    # examples of valid formats
    my $stamp = Badger::Timestamp-&gt;new('2006-03-19 04:20:42');
    my $stamp = Badger::Timestamp-&gt;new('2006-03-19T04:20:42');
    my $stamp = Badger::Timestamp-&gt;new('2006/03/19 04:20:42');
    my $stamp = Badger::Timestamp-&gt;new('2006/03/19T04:20:42');
</pre>
<p>The &quot;Badger::Timestamp&quot; module converts these to the canonical form of &quot;YYYY-MM-DD HH:MM:SS&quot;</p>

<pre>    my $stamp = Badger::Timestamp-&gt;new('2006/03/19T04.20.42');
    print $stamp;       # 2006-03-19 04:20:42
</pre>
<p>You can also construct a &quot;Badger::Timestamp&quot; object by specifying the number of seconds since the epoch. This is the value return by system functions like time() and used for file creation/modification times.</p>

<pre>    my $stamp = Badger::Timestamp-&gt;new(time());
</pre>
<p>Or can can pass it an existing &quot;Badger::Timestamp&quot; object.</p>

<pre>    my $stamp2 = Badger::Timestamp-&gt;new($stamp);
</pre>
<p>If you don't specify any argument then you get the current system time as returned by time().</p>

<pre>    my $now = Badger::Timestamp-&gt;new;
</pre> <h3><b>now()</b></h3>
<p>Returns a &quot;Badger::Timestamp&quot; object representing the current date and time.</p> <h3><b>copy()</b></h3>
<p>Returns a new &quot;Badger::Timestamp&quot; object creates as a copy of the current one.</p>

<pre>    my $copy = $stamp-&gt;copy;
</pre>
<p>This can be useful for making adjustments to a timestamp without affecting the original object.</p>

<pre>    my $later = $stamp-&gt;copy-&gt;adjust( months =&gt; 3 );
</pre> <h3><b>timestamp()</b></h3>
<p>Returns the complete timestamp in canonical form.</p>

<pre>    print $stamp-&gt;timestamp();  # 2006-03-19 04:20:42
</pre>
<p>This method is called automatically whenever the object is used as a string value.</p>

<pre>    print $stamp;               # 2006-03-19 04:20:42
</pre> <h3>format($format)</h3>
<p>Returns a formatted version of the timestamp, generated using the POSIX strftime function.</p>

<pre>    print $stamp-&gt;format('%d-%b-%y');
</pre> <h3><b>date()</b></h3>
<p>Returns the date component of the timestamp.</p>

<pre>    print $stamp-&gt;date();       # 2006-03-19
</pre> <h3><b>year()</b> / <b>years()</b></h3>
<p>Returns the year.</p>

<pre>    print $stamp-&gt;year();       # 2006
</pre>
<p>Can also be called with an argument to change the year.</p>

<pre>    $stamp-&gt;year(2007);
</pre> <h3><b>month()</b> / <b>months()</b></h3>
<p>Returns the month.</p>

<pre>    print $stamp-&gt;month();      # 03
</pre>
<p>Can also be called with an argument to change the yonth.</p>

<pre>    $stamp-&gt;month(04);
</pre> <h3><b>day()</b> / <b>days()</b></h3>
<p>Returns the day.</p>

<pre>    print $stamp-&gt;day();        # 19
</pre>
<p>Can also be called with an argument to change the day.</p>

<pre>    $stamp-&gt;day(20);
</pre> <h3><b>days_in_month()</b></h3>
<p>Returns the number of days in the current month. Accounts correctly for leap years.</p> <h3><b>leap_year()</b></h3>
<p>Returns a true value (1) if the year is a leap year, a false value (0) if not.</p> <h3><b>time()</b></h3>
<p>Returns the time component of the timestamp.</p>

<pre>    print $stamp-&gt;time();       # 04:20:42
</pre> <h3><b>hour()</b> / <b>hours()</b></h3>
<p>Returns the hours.</p>

<pre>    print $stamp-&gt;hours();      # 04
</pre>
<p>Can also be called with an argument to change the hours.</p>

<pre>    $stamp-&gt;hours(05);
</pre> <h3><b>minute()</b> / <b>minutes()</b></h3>
<p>Returns the minutes.</p>

<pre>    print $stamp-&gt;minutes();    # 20
</pre>
<p>Can also be called with an argument to change the minutes.</p>

<pre>    $stamp-&gt;minutes(21);
</pre> <h3><b>second()</b> / <b>seconds()</b></h3>
<p>Returns the seconds.</p>

<pre>    print $stamp-&gt;seconds();    # 42
</pre>
<p>Can also be called with an argument to change the seconds.</p>

<pre>    $stamp-&gt;seconds(42);
</pre> <h3><b>epoch_time()</b></h3>
<p>Returns the timestamp object as the number of seconds since the epoch time.</p> <h3>compare($when)</h3>
<p>This method is used to chronologically compare two timestamps to determine if one is earlier, later, or exactly equal to another.</p>
<p>The method can be passed another &quot;Badger::Timestamp&quot; object to compare against or an argument or arguments from which a &quot;Badger::Timestamp&quot; object can be constructed. If no arguments are passed then it defaults to a comparison against the current time.</p>

<pre>    my $stamp = Badger::Timestamp-&gt;new('2009-01-10 04:20:00');
    $stamp-&gt;before($another_timestamp_object);
    $stamp-&gt;before('2009-04-20 04:20:00');
    $stamp-&gt;before($epoch_seconds);
    $stamp-&gt;before;                          # before now
</pre>
<p>The method returns -1 if the timestamp object represents a time before the timestamp passed as an argument, 1 if it's after, or 0 if it's equal.</p> <h3>equal($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if two timestamps are equal. You can pass it any of the arguments accepted by the <b>compare()</b> method.</p>

<pre>    if ($time1-&gt;equal($time2)) {
        print &quot;both timestamps are equal\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;==&quot; operator, allowing you to perform more natural comparisons.</p>

<pre>    if ($time1 == $time2) {
        print &quot;both timestamps are equal\n&quot;;
    }
</pre> <h3>before($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one timestamp occurs before another. It returns a true value (1) if the first timestamp (the object) is before the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($time1-&gt;before($time2)) {
        print &quot;time1 is before time2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&lt;&quot; operator.</p>

<pre>    if ($time1 &lt; $time2) {
        print &quot;time1 is before time2\n&quot;;
    }
</pre> <h3>after($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one timestamp occurs after another. It returns a true value (1) if the first timestamp (the object) is after the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($time1-&gt;after($time2)) {
        print &quot;time1 is after time2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&gt;&quot; operator.</p>

<pre>    if ($time1 &gt; $time2) {
        print &quot;time1 is after time2\n&quot;;
    }
</pre> <h3>not_equal($when)</h3>
<p>This is an alias to the <b>compare()</b> method. It returns a true value (-1 or +1, both of which Perl considers to be true values) if the timestamps are not equal or false value (0) if they are.</p>

<pre>    if ($time1-&gt;not_equal($time2)) {
        print &quot;time1 is not equal to time2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;!=&quot; operator.</p>

<pre>    if ($time1 != $time2) {
        print &quot;time1 is not equal to time2\n&quot;;
    }
</pre> <h3>not_before($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one timestamp does not occur before another. It returns a true value (1) if the first timestamp (the object) is equal to or after the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($time1-&gt;not_before($time2)) {
        print &quot;time1 is not before time2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&gt;=&quot; operator.</p>

<pre>    if ($time1 &gt;= $time2) {
        print &quot;time1 is not before time2\n&quot;;
    }
</pre> <h3>not_after($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one timestamp does not occur after another. It returns a true value (1) if the first timestamp (the object) is equal to or before the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($time1-&gt;not_after($time2)) {
        print &quot;time1 is not after time2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&lt;=&quot; operator.</p>

<pre>    if ($time1 &lt;= $time2) {
        print &quot;time1 is not after time2\n&quot;;
    }
</pre> <h3>adjust(%adjustments)</h3>
<p>Method to adjust the timestamp by a fixed amount or amounts.</p>

<pre>    # positive adjustment
    $date-&gt;adjust( months =&gt; 6, years =&gt; 1 );
    # negative adjustment
    $date-&gt;adjust( months =&gt; -18, hours =&gt; -200 );
</pre>
<p>Named parameters can be passed as arguments or via a hash reference.</p>

<pre>    $date-&gt;adjust(  months =&gt; -18, hours =&gt; -200  );        # naked
    $date-&gt;adjust({ months =&gt; -18, hours =&gt; -200 });        # clothed
</pre>
<p>You can specify units using singular (second, hour, month, etc) or plural (seconds, hours, minutes, etc) keys. The method will correctly handle values outside the usual ranges. For example, you can specify a change of 18 months, -200 hours, -99 seconds, and so on.</p>
<p>A single non-reference argument is assumed to be a duration which is converted to a number of seconds via the <b>duration()</b> method.</p> <h3>duration($duration)</h3>
<p>Returns the number of seconds in a duration. A single numerical argument is assumed to be a number of seconds and is returned unchanged.</p>

<pre>    $date-&gt;adjust(300);     # 300 seconds
</pre>
<p>A single non-numerical argument should have a suffix indicating the units. In &quot;compact form&quot; this is a single letter. We use lower case &quot;m&quot; for minutes and upper case &quot;M&quot; for months.</p>

<pre>    $date-&gt;adjust(&quot;300s&quot;);  # or &quot;300 seconds&quot;
    $date-&gt;adjust(&quot;90m&quot;);   # or &quot;90 minutes&quot;
    $date-&gt;adjust(&quot;3h&quot;);    # or &quot;3 hours&quot;
    $date-&gt;adjust(&quot;2d&quot;);    # or &quot;2 days&quot;
    $date-&gt;adjust(&quot;6M&quot;);    # or &quot;6 months&quot;
    $date-&gt;adjust(&quot;5y&quot;);    # or &quot;5 years&quot;
</pre>
<p>Alternately you can spell the units out in full as shown in the right column above. However, we only look at the first character of the following word so you can write all sorts of nonsense which we will dutifully accept without complaint.</p>

<pre>    $date-&gt;adjust(&quot;5 sheep&quot;);   # 5 seconds
    $date-&gt;adjust(&quot;9 men&quot;);     # 9 minutes
    $date-&gt;adjust(&quot;3 yaks&quot;);    # 3 years
</pre>
<p>For the sake of convenience, the method will automatically convert the word &quot;month&quot; into &quot;Month&quot; so that the first letter is correctly capitalised.</p> <h2>INTERNAL METHODS</h2> <h3><b>split_timestamp()</b></h3>
<p>Splits a timestamp into its constituent parts.</p> <h3><b>join_timestamp()</b></h3>
<p>Joins the constituent parts of a date back into a timestamp.</p> <h3><b>uncache()</b></h3>
<p>Removes any internally cached items. This is called automatically whenever the timestamp is modified.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
