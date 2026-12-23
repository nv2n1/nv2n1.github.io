---
title: "HTTP::Date(3)"
name: "http-date"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-date/"
description: "HTTP::Date – HTTP::Date - date conversion routines"
---

<p>HTTP::Date – HTTP::Date - date conversion routines</p> <h2>VERSION</h2>
<p>version 6.08</p> <h2>SYNOPSIS</h2>
<pre><code> use HTTP::Date;
 $string = time2str($time);    # Format as GMT ASCII time
 $time = str2time($string);    # convert ASCII date to machine time</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that deal the date formats used by the HTTP protocol (and then some more). Only the first two functions, <b>time2str()</b> and <b>str2time()</b>, are exported by default.</p>
<dl> 
<dt>time2str( [$time] )</dt> 
<dd>The <b>time2str()</b> function converts a machine time (seconds since epoch) to a string. If the function is called without an argument or with an undefined argument, it will use the current time. <p>The string returned is in the format preferred for the HTTP protocol. This is a fixed length subset of the format defined by RFC 1123, represented in Universal Time (GMT). An example of a time stamp in this format is:</p>  <pre>   Sun, 06 Nov 1994 08:49:37 GMT
    </pre> </dd> 
<dt>str2time( $str [, $zone] )</dt> 
<dd>The <b>str2time()</b> function converts a string to machine time. It returns &quot;undef&quot; if the format of $str is unrecognized, otherwise whatever the &quot;Time::Local&quot; functions can make out of the parsed time. Dates before the system's epoch may not work on all operating systems. The time formats recognized are the same as for <b>parse_date()</b>. <p>The function also takes an optional second argument that specifies the default time zone to use when converting the date. This parameter is ignored if the zone is found in the date string itself. If this parameter is missing, and the date string format does not contain any zone specification, then the local time zone is assumed.</p> <p>If the zone is not &quot;&quot;GMT&quot;&quot; or numerical (like &quot;-0800&quot; or &quot;+0100&quot;), then the &quot;Time::Zone&quot; module must be installed in order to get the date recognized.</p> </dd> 
<dt>parse_date( $str )</dt> 
<dd>This function will try to parse a date string, and then return it as a list of numerical values followed by a (possible undefined) time zone specifier; ($year, $month, $day, $hour, $min, $sec, $tz). The $year will be the full 4-digit year, and $month numbers start with 1 (for January). <p>In scalar context the numbers are interpolated in a string of the &quot;YYYY-MM-DD hh:mm:ss TZ&quot;-format and returned.</p> <p>If the date is unrecognized, then the empty list is returned (&quot;undef&quot; in scalar context).</p> <p>As a safeguard against pathological input, strings longer than 64 characters are rejected without being parsed. The length is measured on the string as given, before any leading or trailing whitespace is trimmed, so heavily padded input may be rejected even if its trimmed payload would fit. Every date format this module recognizes is far shorter than this limit.</p> <p>The function is able to parse the following formats:</p>  <pre> &quot;Wed, 09 Feb 1994 22:23:32 GMT&quot;       -- HTTP format
 &quot;Thu Feb  3 17:03:55 GMT 1994&quot;        -- ctime(3) format
 &quot;Thu Feb  3 00:00:00 1994&quot;,           -- ANSI C asctime() format
 &quot;Tuesday, 08-Feb-94 14:15:29 GMT&quot;     -- old rfc850 HTTP format
 &quot;Tuesday, 08-Feb-1994 14:15:29 GMT&quot;   -- broken rfc850 HTTP format
 &quot;03/Feb/1994:17:03:55 -0700&quot;   -- common logfile format
 &quot;09 Feb 1994 22:23:32 GMT&quot;     -- HTTP format (no weekday)
 &quot;08-Feb-94 14:15:29 GMT&quot;       -- rfc850 format (no weekday)
 &quot;08-Feb-1994 14:15:29 GMT&quot;     -- broken rfc850 format (no weekday)
 &quot;1994-02-03 14:15:29 -0100&quot;    -- ISO 8601 format
 &quot;1994-02-03 14:15:29&quot;          -- zone is optional
 &quot;1994-02-03&quot;                   -- only date
 &quot;1994-02-03T14:15:29&quot;          -- Use T as separator
 &quot;19940203T141529Z&quot;             -- ISO 8601 compact format
 &quot;19940203&quot;                     -- only date
 &quot;08-Feb-94&quot;         -- old rfc850 HTTP format    (no weekday, no time)
 &quot;08-Feb-1994&quot;       -- broken rfc850 HTTP format (no weekday, no time)
 &quot;09 Feb 1994&quot;       -- proposed new HTTP format  (no weekday, no time)
 &quot;03/Feb/1994&quot;       -- common logfile format     (no time, no offset)
 &quot;Feb  3  1994&quot;      -- Unix 'ls -l' format
 &quot;Feb  3 17:03&quot;      -- Unix 'ls -l' format
 &quot;11-15-96  03:52PM&quot;   -- Windows 'dir' format
 &quot;11-15-1996  03:52PM&quot; -- Windows 'dir' format with four-digit year
    </pre> <p>The parser ignores leading and trailing whitespace. It also allow the seconds to be missing and the month to be numerical in most formats.</p> <p>Numeric-only dates use day/month/year ordering (the ISO and common European convention), not the US month/day/year ordering. So &quot;3/4/2014&quot; is parsed as 4 March 2014, and a US-style date such as &quot;3/13/2014&quot; returns undef because 13 is not a valid month. To parse US-style dates, swap the first two fields before calling <b>parse_date()</b>.</p> <p>If the year is missing, then we assume that the date is the first matching date <i>before</i> current month. If the year is given with only 2 digits, then <b>parse_date()</b> will select the century that makes the year closest to the current date.</p> </dd> 
<dt>time2iso( [$time] )</dt> 
<dd>Same as <b>time2str()</b>, but returns a &quot;YYYY-MM-DD hh:mm:ss&quot;-formatted string representing time in the local time zone.</dd> 
<dt>time2isoz( [$time] )</dt> 
<dd>Same as <b>time2str()</b>, but returns a &quot;YYYY-MM-DD hh:mm:ssZ&quot;-formatted string representing Universal Time.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;time&quot; in perlfunc, Time::Zone</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1995 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
