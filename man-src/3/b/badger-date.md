---
title: "Badger::Date(3)"
name: "badger-date"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-date/"
description: "Badger::Date – simple object representation of a date"
---

<p>Badger::Date – simple object representation of a date</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Date;
    # date defaults to today to date/time now
    my $date = Badger::Date-&gt;new();
    my $date = Badger::Date-&gt;today();
    # or from ISO-8601 date (or similar)
    my $stamp = Badger::Date-&gt;new('2015-03-19');
    # or from individual arguments
    my $date = Badger::Date-&gt;new(
        year    =&gt; 2015,
        month   =&gt; 3,
        day     =&gt; 19
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a small and simple object for representing a date. Its scope is intentionally limited to the kind of applications that require very basic date functionality with minimal overhead.</p>
<p>For any non-trivial date manipulation you should almost certainly be using the most excellent DateTime modules instead.</p>
<p>This code is derived from Badger::Timestamp.</p> <h2>EXPORTABLE SUBROUTINES</h2> <h3>DATE</h3>
<p>This is a shortcut aliases to &quot;Badger::Date&quot;.</p>

<pre>    use Badger::Date 'DATE';
    my $date = DATE-&gt;new();         # same as Badger::Date-&gt;new();
</pre> <h3><b>Date()</b></h3>
<p>This subroutine returns the name of the &quot;Badger::Date&quot; class when called without arguments. Thus it can be used as an alias for &quot;Badger::Date&quot; as per DATE.</p>

<pre>    use Badger::Date 'Date';
    my $ts = Date-&gt;new();  # same as Badger::Date-&gt;new();
</pre>
<p>When called with arguments, it creates a new &quot;Badger::Date&quot; object.</p>

<pre>    my $ts = Date($date);  # same as Badger::Date-&gt;new($date);
</pre> <h3><b>Today()</b></h3>
<p>Returns a &quot;Badger::Date&quot; for the current date.</p> <h2>METHODS</h2> <h3>new('YYYY-MM-DD')</h3>
<p>Constructor method to create a new &quot;Badger::Date&quot; object from a date string or seconds since the epoch.</p>
<p>The date should contain 4 digits for the year and two for each of the month and day separated by any non-numerical characters.</p>

<pre>    # examples of valid formats
    my $date = Badger::Date-&gt;new('2015-03-19');
    my $date = Badger::Date-&gt;new('2015/03/19');
</pre>
<p>The &quot;Badger::Date&quot; module converts these to the canonical form of &quot;YYYY-MM-DD&quot;</p>

<pre>    my $date = Badger::Date-&gt;new('2015/03/19');
    print $date;       # 2015-03-19
</pre>
<p>You can also construct a &quot;Badger::Date&quot; object by specifying the number of seconds since the epoch. This is the value return by system functions like time() and used for file creation/modification times.</p>

<pre>    my $stamp = Badger::Date-&gt;new(time());
</pre>
<p>Or can can pass it an existing &quot;Badger::Date&quot; object.</p>

<pre>    my $stamp2 = Badger::Date-&gt;new($stamp);
</pre>
<p>If you don't specify any argument then you get the current system time as returned by time().</p>

<pre>    my $now = Badger::Date-&gt;new;
</pre> <h3><b>today()</b></h3>
<p>Returns a &quot;Badger::Date&quot; object representing the current date.</p> <h3><b>copy()</b></h3>
<p>Returns a new &quot;Badger::Date&quot; object creates as a copy of the current one.</p>

<pre>    my $copy = $date-&gt;copy;
</pre>
<p>This can be useful for making adjustments to a date without affecting the original object.</p>

<pre>    my $later = $date-&gt;copy-&gt;adjust( months =&gt; 3 );
</pre> <h3><b>date()</b></h3>
<p>Returns the complete date in canonical form.</p>

<pre>    print $date-&gt;date();  # 2015-03-19
</pre>
<p>This method is called automatically whenever the object is used as a string value.</p>

<pre>    print $date;               # 2015-03-19
</pre> <h3>format($format)</h3>
<p>Returns a formatted version of the timestamp, generated using the POSIX strftime function.</p>

<pre>    print $date-&gt;format('%d-%b-%y');
</pre> <h3><b>year()</b> / <b>years()</b></h3>
<p>Returns the year.</p>

<pre>    print $date-&gt;year();       # 2015
</pre>
<p>Can also be called with an argument to change the year.</p>

<pre>    $date-&gt;year(2016);
</pre> <h3><b>month()</b> / <b>months()</b></h3>
<p>Returns the month.</p>

<pre>    print $date-&gt;month();      # 03
</pre>
<p>Can also be called with an argument to change the yonth.</p>

<pre>    $date-&gt;month(04);
</pre> <h3><b>day()</b> / <b>days()</b></h3>
<p>Returns the day.</p>

<pre>    print $date-&gt;day();        # 19
</pre>
<p>Can also be called with an argument to change the day.</p>

<pre>    $date-&gt;day(20);
</pre> <h3><b>days_in_month()</b></h3>
<p>Returns the number of days in the current month. Accounts correctly for leap years.</p> <h3><b>leap_year()</b></h3>
<p>Returns a true value (1) if the year is a leap year, a false value (0) if not.</p> <h3><b>epoch_time()</b></h3>
<p>Returns the timestamp object as the number of seconds since the epoch time.</p> <h3>compare($when)</h3>
<p>This method is used to chronologically compare two dates to determine if one is earlier, later, or exactly equal to another.</p>
<p>The method can be passed another &quot;Badger::Date&quot; object to compare against or an argument or arguments from which a &quot;Badger::Date&quot; object can be constructed. If no arguments are passed then it defaults to a comparison against the current time.</p>

<pre>    my $date    = Badger::Date-&gt;new('2015-01-10');
    my $compare = Badger::Date-&gt;new('2015-03-19');
    $date-&gt;before($compare);           # date object
    $date-&gt;before('2015-03-19');       # literal date
    $date-&gt;before($epoch_seconds);     # epoch seconds, e.g. from file time
    $date-&gt;before;                     # before now
</pre>
<p>The method returns -1 if the date object represents a date before the date passed as an argument, 1 if it's after, or 0 if it's equal.</p> <h3>equal($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if two timestamps are equal. You can pass it any of the arguments accepted by the <b>compare()</b> method.</p>

<pre>    if ($date1-&gt;equal($date2)) {
        print &quot;both dates are equal\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;==&quot; operator, allowing you to perform more natural comparisons.</p>

<pre>    if ($date1 == $date2) {
        print &quot;both date are equal\n&quot;;
    }
</pre> <h3>before($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one date occurs before another. It returns a true value (1) if the first timestamp (the object) is before the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($date1-&gt;before($date2)) {
        print &quot;$date1 is before $date2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&lt;&quot; operator.</p>

<pre>    if ($date1 &lt; $date2) {
        print &quot;$date1 is before $date2\n&quot;;
    }
</pre> <h3>after($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one date occurs after another. It returns a true value (1) if the first date (the object) is after the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($date1-&gt;after($date2)) {
        print &quot;$date1 is after $date2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&gt;&quot; operator.</p>

<pre>    if ($date1 &gt; $date2) {
        print &quot;$date1 is after $date2\n&quot;;
    }
</pre> <h3>not_equal($when)</h3>
<p>This is an alias to the <b>compare()</b> method. It returns a true value (-1 or +1, both of which Perl considers to be true values) if the dates are not equal or false value (0) if they are.</p>

<pre>    if ($date1-&gt;not_equal($date2)) {
        print &quot;$date1 is not equal to $date2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;!=&quot; operator.</p>

<pre>    if ($date1 != $date2) {
        print &quot;$date1 is not equal to $date2\n&quot;;
    }
</pre> <h3>not_before($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one date does not occur before another. It returns a true value (1) if the first date (the object) is equal to or after the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($date1-&gt;not_before($date2)) {
        print &quot;$date1 is not before $date2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&gt;=&quot; operator.</p>

<pre>    if ($date1 &gt;= $date2) {
        print &quot;$date1 is not before $date2\n&quot;;
    }
</pre> <h3>not_after($when)</h3>
<p>This is a method of convenience which uses <b>compare()</b> to test if one date does not occur after another. It returns a true value (1) if the first date (the object) is equal to or before the second (the argument), or a false value (0) otherwise.</p>

<pre>    if ($date1-&gt;not_after($date2)) {
        print &quot;$date1 is not after $date2\n&quot;;
    }
</pre>
<p>This method is overloaded onto the &quot;&lt;=&quot; operator.</p>

<pre>    if ($date1 &lt;= $date2) {
        print &quot;$date1 is not after $date2\n&quot;;
    }
</pre> <h3>adjust(%adjustments)</h3>
<p>Method to adjust the date by a fixed amount or amounts.</p>

<pre>    # positive adjustment
    $date-&gt;adjust( months =&gt; 6, years =&gt; 1 );
    # negative adjustment
    $date-&gt;adjust( months =&gt; -18 );
</pre>
<p>Named parameters can be passed as arguments or via a hash reference.</p>

<pre>    $date-&gt;adjust(  months =&gt; -18  );        # naked
    $date-&gt;adjust({ months =&gt; -18 });        # clothed
</pre>
<p>You can specify units using singular (day, month, year) or plural (days, months, years) keys. The method will correctly handle values outside the usual ranges. For example, you can specify a change of 18 months, -2000 days, and so on.</p>
<p>A single non-reference argument is assumed to be a duration which is converted to a number of seconds via the <b>duration()</b> method.</p> <h3>duration($duration)</h3>
<p>Returns the number of seconds in a duration. A single numerical argument is assumed to be a number of seconds and is returned unchanged.</p>

<pre>    $date-&gt;adjust(300);     # 300 seconds
</pre>
<p>A single non-numerical argument should have a suffix indicating the units. In &quot;compact form&quot; this is a single letter. We use lower case &quot;m&quot; for minutes and upper case &quot;M&quot; for months.</p>

<pre>    $date-&gt;adjust(&quot;2d&quot;);    # or &quot;2 days&quot;
    $date-&gt;adjust(&quot;6M&quot;);    # or &quot;6 months&quot;
    $date-&gt;adjust(&quot;5y&quot;);    # or &quot;5 years&quot;
</pre>
<p>Alternately you can spell the units out in full as shown in the right column above. However, we only look at the first character of the following word so you can write all sorts of nonsense which we will dutifully accept without complaint.</p>

<pre>    $date-&gt;adjust(&quot;5 Monkeys&quot;); # 5 months
    $date-&gt;adjust(&quot;9 doobies&quot;); # 9 days
    $date-&gt;adjust(&quot;3 yaks&quot;);    # 3 years
</pre>
<p>For the sake of convenience, the method will automatically convert the word &quot;month&quot; into &quot;Month&quot; so that the first letter is correctly capitalised.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2015 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
