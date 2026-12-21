---
title: "Date::Parse(3)"
name: "date-parse"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-parse/"
description: "Date::Parse – Parse date strings into time values"
---

<p>Date::Parse – Parse date strings into time values</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>    use Date::Parse;
    my $date = "Wed, 16 Jun 94 07:29:35 CST";
    my $time = str2time($date);
    my ($ss,$mm,$hh,$day,$month,$year,$zone) = strptime($date);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Date::Parse&quot; provides two routines for parsing date strings into time values.</p>
<dl> 
<dt>str2time(DATE [, ZONE [, EPOCH]])</dt> 
<dd>&quot;str2time&quot; parses &quot;DATE&quot; and returns a unix time value, or undef upon failure. &quot;ZONE&quot;, if given, specifies the timezone to assume when parsing if the date string does not specify a timezone. &quot;EPOCH&quot;, if given, is a unix epoch value used as the reference time when filling in missing date components (month, day, or year). Defaults to time(). Useful when the current system clock cannot be trusted or when parsing dates relative to a known reference point.</dd> 
<dt>strptime(DATE [, ZONE])</dt> 
<dd>&quot;strptime&quot; takes the same arguments as str2time but returns an array of values &quot;($ss,$mm,$hh,$day,$month,$year,$zone,$century)&quot;. Elements are only defined if they could be extracted from the date string. An empty array is returned upon failure. <p>The return values follow the same conventions as Perl's built-in &quot;localtime&quot; and &quot;gmtime&quot; functions:</p> </dd>
</dl> <dl> 
<dt>$month</dt> 
<dd>0-indexed: 0 = January, 1 = February, ..., 11 = December.</dd> 
<dt>$year</dt> 
<dd>Years since 1900. For example, the year 2015 is returned as 115, and 1995 is returned as 95. To recover the full 4-digit year: &quot;$year + 1900&quot;.</dd> 
<dt>$zone</dt> 
<dd>Timezone offset in seconds from UTC, or &quot;undef&quot; if no timezone was specified in the input string.</dd> 
<dt>$century</dt> 
<dd>Defined only when a 4-digit year was present in the input. Its value is &quot;int($full_year / 100)&quot; (e.g. 20 for the year 2015). When $century is defined, &quot;$year + 1900&quot; gives the original 4-digit year.</dd>
</dl> <p>For example, strptime(&quot;2015-01-24T09:08:17&quot;) returns:</p>

<pre>    ($ss, $mm, $hh, $day, $month, $year, $zone, $century)
    ( 17,   8,   9,   24,      0,   115,  undef,     20 )
    #                          ^--- January (0-indexed)
    #                               ^--- 2015 - 1900
    #                                          ^--- not in input
    #                                                 ^--- int(2015/100)
</pre> <h2>NAME</h2>
<p>Date::Parse - Parse date strings into time values</p> <h2>MULTI-LANGUAGE SUPPORT</h2>
<p>Date::Parse is capable of parsing dates in several languages, these include English, French, German and Italian.</p>

<pre>    $lang = Date::Language-&gt;new('German');
    $lang-&gt;str2time(&quot;25 Jun 1996 21:09:55 +0100&quot;);
</pre> <h2>EXAMPLE DATES</h2>
<p>Below is a sample list of dates that are known to be parsable with Date::Parse</p>

<pre> 1995-01-24T09:08:17.1823213           ISO-8601
 Wed, 16 Jun 94 07:29:35 CST           Comma and day name are optional
 Thu, 13 Oct 94 10:13:13 -0700
 Wed, 9 Nov 1994 09:50:32 -0500 (EST)  Text in ()'s will be ignored.
 21 dec 17:05                          Will be parsed in the current time zone
 21-dec 17:05
 21/dec 17:05
 21/dec/93 17:05
 1999 10:02:18 &quot;GMT&quot;
 16 Nov 94 22:28:20 PST
</pre> <h2>BUGS</h2>
<p>When both the month and the date are specified in the date as numbers they are always parsed assuming that the month number comes before the date. This is the usual format used in American dates.</p>
<p>The reason why it is like this and not dynamic is that it must be deterministic. Several people have suggested using the current locale, but this will not work as the date being parsed may not be in the format of the current locale.</p>
<p>My plans to address this, which will be in a future release, is to allow the programmer to state what order they want these values parsed in.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2009 Graham Barr. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
