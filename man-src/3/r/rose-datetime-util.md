---
title: "Rose::DateTime::Util(3)"
name: "rose-datetime-util"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-datetime-util/"
description: "Rose::DateTime::Util – Some simple DateTime wrapper functions."
---

<p>Rose::DateTime::Util – Some simple DateTime wrapper functions.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Rose::DateTime::Util qw(:all);
    $now  = parse_date('now');
    $then = parse_date('12/25/2001 11pm');
    print $now-&gt;day_of_week; # e.g., "Monday"
    # "December 25th 2001 at 11:00:00 PM"
    $date_text = format_date($then, "%B %E %Y at %t");</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DateTime::Util is a thin wrapper around DateTime that provides a very simple date parser and a few extra date formatting options.</p> <h2>EXPORTS</h2>
<p>Rose::DateTime::Util does not export any function names by default.</p>
<p>The 'all' tag:</p>

<pre>    use Rose::DateTime::Util qw(:all);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    format_date()
    parse_date()
    parse_epoch()
    parse_european_date()
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>error</b></dt> 
<dd>Returns a message describing the last error that occurred.</dd> 
<dt><b>european_dates [BOOL]</b></dt> 
<dd>Get or set a boolean flag that determines how &quot;xx/xx/xxxx&quot; dates are parsed by the parse_date function. If set to a false-but-defined value, then such dates are parsed as &quot;mm/dd/yyyy&quot;. If set to true, then they're parsed as &quot;dd/mm/yyyy&quot;. If set to undef, then the attribute resets to its initial value, which is determined as described below. <p>The initial value of this attribute is chosen based on the current locale as stored in DateTime's DefaultLocale setting. This initial value is looked up only once. Any subsequent changes to DateTime's DefaultLocale setting will be ignored until/unless this attribute is reset to undef.</p> </dd> 
<dt><b>time_zone [TZ]</b></dt> 
<dd>Get or set the default time zone. This value is passed to DateTime-&gt;new(...) as the value of the &quot;time_zone&quot; parameter when <b>parse_date()</b> creates the DateTime object that it returns. The default value is &quot;floating&quot;.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>format_date DATETIME, FORMAT1, FORMAT2 ...</b></dt> 
<dd>Takes a DateTime object and a list of format strings. In list context, it returns a list of strings with the formats interpolated. In scalar context, it returns a single string constructed by joining all of the list-context return values with single spaces. Examples:  <pre>  # $s = 'Friday 5PM' 
  $s = format_date(parse_date('1/23/2004 17:00'), '%A, %I%p');
  # @s = ('Friday', 5, 'PM')
  @s = format_date(parse_date('1/23/2004 17:00'), '%A', '%I', '%p');
  # $s = 'Friday 5 PM' 
  $s = format_date(parse_date('1/23/2004 17:00'), '%A', '%I', '%p');
    </pre> <p>Returns undef on failure, or if passed an undefined value for DATETIME. An exception will be raised if the DATETIME argument is defined, but is not a DateTime object.</p> <p>The supported formats are mostly based on those supported by DateTime's &quot;strftime()&quot; method. Rose::DateTime::Util calls DateTime's &quot;strftime()&quot; method when interpolating these formats.</p> <p>Note that the %t and %F formats are <i>not</i> passed to &quot;strftime()&quot;, but are handled by Rose::DateTime::Util instead. See the &quot;Non-standard formats&quot; section below.</p> <p>The &quot;strftime()&quot;-compatible formats listed below have been transcribed from the DateTime documentation for the sake of convenience, but the DateTime documentation is the definitive source.</p> <p>Using any format strings not in the &quot;strftime()&quot;-compatible set will be slightly slower.</p> <p><b></b><b>&quot;strftime()&quot;</b><b>-compatible formats</b></p> </dd>
</dl> <ul> <li>%a <p>The abbreviated weekday name.</p> </li> <li>%A <p>The full weekday name.</p> </li> <li>%b <p>The abbreviated month name.</p> </li> <li>%B <p>The full month name.</p> </li> <li>%c <p>The default datetime format for the object's locale.</p> </li> <li>%C <p>The century number (year/100) as a 2-digit integer.</p> </li> <li>%d <p>The day of the month as a decimal number (range 01 to 31).</p> </li> <li>%D <p>Equivalent to %m/%d/%y. This is not a good standard format if you have want both Americans and Europeans to understand the date!</p> </li> <li>%e <p>Like %d, the day of the month as a decimal number, but a leading zero is replaced by a space.</p> </li> <li>%G <p>The ISO 8601 year with century as a decimal number. The 4-digit year corresponding to the ISO week number (see %V). This has the same format and value as %y, except that if the ISO week number belongs to the previous or next year, that year is used instead. (TZ)</p> </li> <li>%g <p>Like %G, but without century, i.e., with a 2-digit year (00-99).</p> </li> <li>%h <p>Equivalent to %b.</p> </li> <li>%H <p>The hour as a decimal number using a 24-hour clock (range 00 to 23).</p> </li> <li>%I <p>The hour as a decimal number using a 12-hour clock (range 01 to 12).</p> </li> <li>%j <p>The day of the year as a decimal number (range 001 to 366).</p> </li> <li>%k <p>The hour (24-hour clock) as a decimal number (range 0 to 23); single digits are preceded by a blank. (See also %H.)</p> </li> <li>%l <p>The hour (12-hour clock) as a decimal number (range 1 to 12); single digits are preceded by a blank. (See also %I.)</p> </li> <li>%m <p>The month as a decimal number (range 01 to 12).</p> </li> <li>%M <p>The minute as a decimal number (range 00 to 59).</p> </li> <li>%n <p>A newline character.</p> </li> <li>%N <p>The fractional seconds digits. Default is 9 digits (nanoseconds).</p>  <pre>  %3N   milliseconds (3 digits)
  %6N   microseconds (6 digits)
  %9N   nanoseconds  (9 digits)
    </pre> </li> <li>%p <p>Either `AM' or `PM' according to the given time value, or the corresponding strings for the current locale. Noon is treated as `pm' and midnight as `am'.</p> </li> <li>%P <p>Like %p but in lowercase: `am' or `pm' or a corresponding string for the current locale.</p> </li> <li>%r <p>The time in a.m. or p.m. notation. In the POSIX locale this is equivalent to `%I:%M:%S %p'.</p> </li> <li>%R <p>The time in 24-hour notation (%H:%M). (SU) For a version including the seconds, see %T below.</p> </li> <li>%s <p>The number of seconds since the epoch.</p> </li> <li>%S <p>The second as a decimal number (range 00 to 61).</p> </li> <li>%T <p>The time in 24-hour notation (%H:%M:%S).</p> </li> <li>%u <p>The day of the week as a decimal, range 1 to 7, Monday being 1. See also %w.</p> </li> <li>%U <p>The week number of the current year as a decimal number, range 00 to 53, starting with the first Sunday as the first day of week 01. See also %V and %W.</p> </li> <li>%V <p>The ISO 8601:1988 week number of the current year as a decimal number, range 01 to 53, where week 1 is the first week that has at least 4 days in the current year, and with Monday as the first day of the week. See also %U and %W.</p> </li> <li>%w <p>The day of the week as a decimal, range 0 to 6, Sunday being 0. See also %u.</p> </li> <li>%W <p>The week number of the current year as a decimal number, range 00 to 53, starting with the first Monday as the first day of week 01.</p> </li> <li>%x <p>The default date format for the object's locale.</p> </li> <li>%X <p>The default time format for the object's locale.</p> </li> <li>%y <p>The year as a decimal number without a century (range 00 to 99).</p> </li> <li>%Y <p>The year as a decimal number including the century.</p> </li> <li>%z <p>The time-zone as hour offset from UTC. Required to emit RFC822-conformant dates (using &quot;%a, %d %b %Y %H:%M:%S %z&quot;).</p> </li> <li>%Z <p>The time zone or name or abbreviation.</p> </li> <li>%% <p>A literal `%' character.</p> </li> <li>%{method} <p>Any method name may be specified using the format &quot;%{method}&quot; name where &quot;method&quot; is a valid DateTime object method.</p> </li>
</ul> <p><b>Non-standard formats</b></p>
<ul> <li>%E <p>Day of the month word (1st, 2nd, 3rd, ... 31st)</p> </li> <li>%f <p>Month number (1, 2, 3, ... 12)</p> </li> <li>%F <p>&quot;%A, %B %E %Y&quot; (Wednesday, April 4th 2001)</p> </li> <li>%i <p>Hour, 12-hour (1, 2, 3, ... 12)</p> </li> <li>%t <p>Time as &quot;%l:%M:%S %p&quot; (1:23:45 PM)</p> </li>
</ul> 
<dl> 
<dt><b>parse_european_date TEXT [, TIMEZONE]</b></dt> 
<dd>This function works the same as the parse_date function, except it forces Eurpoean-style date parsing. In other words, this:  <pre>    parse_european_date($date, $tz);
    </pre> <p>is equivalent to this:</p>  <pre>    # Save old value of the European date setting
    my $save = Rose::DateTime::Util-&gt;european_dates;
    # Turn European date parsing on
    Rose::DateTime::Util-&gt;european_dates(1);
    # Parse the date
    parse_date($date, $tz);
    # Restore the old European date setting
    Rose::DateTime::Util-&gt;european_dates($save);
    </pre> </dd> 
<dt><b>parse_date TEXT [, TIMEZONE]</b></dt> 
<dd>Attempts to parse the date described by TEXT. Returns a DateTime object, or undef on failure, with an error message available via Rose::DateTime::Util-&gt;<b>error()</b>. <p>If a DateTime object is passed in place of the TEXT argument, it is returned as-is if there is no TIMEZONE argument, or after having set_time_zone(TIMEZONE) called on it if there is a TIMEZONE argument.</p> <p>Since the time zone is not part of any of the supported date string formats, <b>parse_date()</b> takes an optional TIMEZONE argument which is passed to the DateTime constructor as the value of the &quot;time_zone&quot; parameter. In the absence of a TIMEZONE argument to &quot;parwse_date()&quot;, the time zone defaults to the value returned by the <b>time_zone()</b> class method (&quot;floating&quot;, by default)</p> <p>The formats understood and their interpretations are listed below. Square brackets are used to indicate optional portions of the formats.</p> </dd>
</dl> <dl> 
<dt>now</dt> 
<dd>Right now. Also valid with an exclamation point: &quot;now!&quot;</dd> 
<dt>today</dt> 
<dd>Today, at 00:00:00.</dd> 
<dt>yyyy mm dd</dt> 
 
<dt>yyyy mm dd [hh? am/pm]</dt> 
 
<dt>yyyy mm dd [hh?:mm [am/pm]]</dt> 
 
<dt>yyyy mm dd [hh?:mm:ss [am/pm]]</dt> 
 
<dt>yyyy mm dd [hh?:mm:ss.nnnnnnnnn [am/pm]]</dt> 
<dd>Exact date and time. Also valid without spaces, with hyphens (&quot;-&quot;), periods (&quot;.&quot;), or underscores (&quot;_&quot;) between the year, month, and day, and with a &quot;T&quot;, hyphen, period, or underscore between the date and time. The time is optional and defaults to 00:00:00. The am/pm part is optional unless only the &quot;hh&quot; (hours) part of the time is specified. Fractional seconds take a maximum of 9 digits, but fewer are also acceptable.</dd> 
<dt>mm/dd/yyyy [hh[:mm[:ss[.nnnnnnnnn]]]] [am/pm]</dt> 
<dd>Exact date and time. Also valid with hyphens (&quot;-&quot;), periods (&quot;.&quot;), or underscores (&quot;_&quot;) instead of slashes (&quot;/&quot;), and with a &quot;T&quot;, hyphen, period, or underscore between the date and time. The time is optional and defaults to 00:00:00. The am/pm part is optional. Fractional seconds take a maximum of 9 digits, but fewer are also acceptable. <p>This format is only valid when european_dates is set to <b>false</b> (which is the default).</p> </dd> 
<dt>dd/mm/yyyy [hh[:mm[:ss[.nnnnnnnnn]]]] [am/pm]</dt> 
<dd>Exact date and time. Also valid with hyphens (&quot;-&quot;), periods (&quot;.&quot;), or underscores (&quot;_&quot;) instead of slashes (&quot;/&quot;). The time is optional and defaults to 00:00:00. The am/pm part is optional. Fractional seconds take a maximum of 9 digits, but fewer are also acceptable. <p>This format is only valid when european_dates is set to <b>true</b>.</p> </dd> 
<dt>[-]infinity</dt> 
<dd>Positive or negative infinity. Case insensitive.</dd> 
<dt>[-]dddddddddd[.nnnnnnnnn] seconds)</dt> 
<dd>A positive or negative number with optional fractional seconds is interpreted as seconds since the Unix epoch. Fractional seconds take a maximum of 9 digits, but fewer are also acceptable.</dd>
</dl> 
<dl> 
<dt><b>parse_epoch TEXT [, TIMEZONE]</b></dt> 
<dd>This function is the same as parse_date except that it prefers Unix epoch values in cases where this format conflicts with another. Example:  <pre>    $arg = '19991231';
    $dt = parse_date($arg);  # Dec 31, 1999
    $dt = parse_epoch($arg); # Aug 20, 1970
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>DateTime, DateTime::TimeZone</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
