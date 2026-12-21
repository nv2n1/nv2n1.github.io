---
title: "Date::Format(3)"
name: "date-format"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-format/"
description: "Date::Format – Date formatting subroutines"
---

<p>Date::Format – Date formatting subroutines</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>        use Date::Format;
        my @lt = localtime(time);
        my $template = "....";
        print time2str($template, time);
        print strftime($template, @lt);
        my $zone;
        print time2str($template, time, $zone);
        print strftime($template, @lt, $zone);
        print ctime(time);
        print asctime(@lt);
        print ctime(time, $zone);
        print asctime(@lt, $zone);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides routines to format dates into ASCII strings. They correspond to the C library routines &quot;strftime&quot; and &quot;ctime&quot;.</p>
<dl> 
<dt>time2str(TEMPLATE, TIME [, ZONE [, LANGUAGE]])</dt> 
<dd>&quot;time2str&quot; converts &quot;TIME&quot; into an ASCII string using the conversion specification given in &quot;TEMPLATE&quot;. &quot;ZONE&quot; if given specifies the zone which the output is required to be in, &quot;ZONE&quot; defaults to your current zone. &quot;LANGUAGE&quot; if given specifies the language for day and month names (e.g. 'German', 'French'); defaults to 'English'.</dd> 
<dt>strftime(TEMPLATE, TIME [, ZONE])</dt> 
<dd>&quot;strftime&quot; is similar to &quot;time2str&quot; with the exception that the time is passed as an array, such as the array returned by &quot;localtime&quot;.</dd> 
<dt>ctime(TIME [, ZONE])</dt> 
<dd>&quot;ctime&quot; calls &quot;time2str&quot; with the given arguments using the conversion specification &quot;%a %b %e %T %Y\n&quot;</dd> 
<dt>asctime(TIME [, ZONE])</dt> 
<dd>&quot;asctime&quot; calls &quot;time2str&quot; with the given arguments using the conversion specification &quot;%a %b %e %T %Y\n&quot;</dd>
</dl> <h2>NAME</h2>
<p>Date::Format - Date formatting subroutines</p> <h2>MULTI-LANGUAGE SUPPORT</h2>
<p>Date::Format is capable of formatting into several languages. You can pass an optional language name directly to &quot;time2str&quot;:</p>

<pre>        time2str(&quot;%a %b %e %T %Y\n&quot;, time, undef, 'German');
        time2str(&quot;%a %b %e %T %Y\n&quot;, time, 'GMT',  'French');
</pre>
<p>Alternatively, create a language-specific object and call methods on it, see Date::Language:</p>

<pre>        my $lang = Date::Language-&gt;new('German');
        $lang-&gt;time2str(&quot;%a %b %e %T %Y\n&quot;, time);
</pre> <h2>CONVERSION SPECIFICATION</h2>
<p>Each conversion specification is replaced by appropriate characters as described in the following list. The appropriate characters are determined by the LC_TIME category of the program's locale.</p>

<pre>        %%      PERCENT
        %a      day of the week abbr
        %A      day of the week
        %b      month abbr
        %B      month
        %c      MM/DD/YY HH:MM:SS
        %C      ctime format: Sat Nov 19 21:05:57 1994
        %d      numeric day of the month, with leading zeros (eg 01..31)
        %e      like %d, but a leading zero is replaced by a space (eg  1..32)
        %D      MM/DD/YY
        %G      GPS week number (weeks since January 6, 1980)
        %h      month abbr
        %H      hour, 24 hour clock, leading 0's)
        %I      hour, 12 hour clock, leading 0's)
        %j      day of the year
        %k      hour
        %l      hour, 12 hour clock
        %L      month number, starting with 1
        %m      month number, starting with 01
        %M      minute, leading 0's
        %n      NEWLINE
        %o      ornate day of month -- &quot;1st&quot;, &quot;2nd&quot;, &quot;25th&quot;, etc.
        %p      AM or PM
        %P      am or pm (Yes %p and %P are backwards :)
        %q      Quarter number, starting with 1
        %r      time format: 09:05:57 PM
        %R      time format: 21:05
        %s      seconds since the Epoch, UCT
        %S      seconds, leading 0's
        %t      TAB
        %T      time format: 21:05:57
        %U      week number, Sunday as first day of week
        %w      day of the week, numerically, Sunday == 0
        %W      week number, Monday as first day of week
        %x      date format: 11/19/94
        %X      time format: 21:05:57
        %y      year (2 digits)
        %Y      year (4 digits)
        %Z      timezone in ascii. eg: PST
        %z      timezone in format -/+0000
</pre>
<p>%d, %e, %H, %I, %j, %k, %l, %m, %M, %q, %y and %Y can be output in Roman numerals by prefixing the letter with &quot;O&quot;, e.g. %OY will output the year as roman numerals.</p> <h2>LIMITATION</h2>
<p>The functions in this module are limited to the time range that can be represented by the time_t data type, i.e. 1901-12-13 20:45:53 GMT to 2038-01-19 03:14:07 GMT.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2009 Graham Barr. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
