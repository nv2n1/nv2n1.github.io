---
title: "DateTime::Format::HTTP(3)"
name: "datetime-format-http"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-http/"
description: "DateTime::Format::HTTP – Date conversion routines"
---

<p>DateTime::Format::HTTP – Date conversion routines</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::HTTP;
    my $class = 'DateTime::Format::HTTP';
    $string = $class-&gt;format_datetime($dt); # Format as GMT ASCII time
    $time = $class-&gt;parse_datetime($string); # convert ASCII date to machine time</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that deal the date formats used by the HTTP protocol (and then some more).</p> <h2>METHODS</h2> <h3>parse_datetime( $str [, $zone] )</h3>
<p>The <b>parse_datetime()</b> function converts a string to machine time. It throws an error if the format of $str is unrecognized, or the time is outside the representable range. The time formats recognized are listed below.</p>
<p>The function also takes an optional second argument that specifies the default time zone to use when converting the date. This parameter is ignored if the zone is found in the date string itself. If this parameter is missing, and the date string format does not contain any zone specification, then the floating time zone is used.</p>
<p>The zone should be one that is recognized by DateTime::TimeZone.</p>
<p>Actual parsing is done with the HTTP::Date module. At the time of writing it supports the formats listed next. Consult that module's documentation in case the list has been changed.</p>

<pre> &quot;Wed, 09 Feb 1994 22:23:32 GMT&quot;       -- HTTP format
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
 &quot;11-15-96  03:52PM&quot; -- Windows 'dir' format
</pre>
<p>The parser ignores leading and trailing whitespace. It also allow the seconds to be missing and the month to be numerical in most formats.</p>
<p>If the year is missing, then we assume that the date is the first matching date <i>before</i> current month. If the year is given with only 2 digits, then <b>parse_date()</b> will select the century that makes the year closest to the current date.</p> <h3><b>format_datetime()</b></h3>
<p>The format_datetime() method converts a DateTime to a string. If the function is called without an argument, it will use the current time.</p>
<p>The string returned is in the format preferred for the HTTP protocol. This is a fixed length subset of the format defined by RFC 1123, represented in Universal Time (GMT). An example of a time stamp in this format is:</p>

<pre>   Sun, 06 Nov 1994 08:49:37 GMT
</pre> <h3>format_iso( [$time] )</h3>
<p>Same as <b>format_datetime()</b>, but returns a &quot;YYYY-MM-DD hh:mm:ss&quot;-formatted string representing time in the local time zone. It is <b>strongly</b> recommended that you use &quot;format_isoz&quot; or &quot;format_datetime&quot; instead (as these provide time zone indication).</p> <h3>format_isoz( [$dt] )</h3>
<p>Same as <b>format_iso()</b>, but returns a &quot;YYYY-MM-DD hh:mm:ssZ&quot;-formatted string representing Universal Time.</p> <h2>THANKS</h2>
<p>Gisle Aas (GAAS) for writing HTTP::Date.</p>
<p>Iain, for never quite finishing &quot;HTTP::Date::XS&quot;.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p>
<p>Alternatively, log them via the CPAN RT system via the web or email:</p>

<pre>    http://rt.cpan.org/NoAuth/ReportBug.html?Queue=DateTime%3A%3AFormat%3A%3AHTTP
    bug-datetime-format-http@rt.cpan.org
</pre>
<p>This makes it much easier for me to track things and thus means your problem is less likely to be neglected.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright Iain Truskett, 2003. All rights reserved. Sections of the documentation Gisle Aas, 1995-1999. Changes since version 0.35 copyright David Rolsky, 2004.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.000 or, at your option, any later version of Perl 5 you may have available.</p>
<p>The full text of the licences can be found in the <i>Artistic</i> and <i>COPYING</i> files included with this module, or in perlartistic and perlgpl as supplied with Perl 5.8.1 and later.</p> <h2>AUTHOR</h2>
<p>Originally written by Iain Truskett &lt;spoon@cpan.org&gt;, who died on December 29, 2003.</p>
<p>Maintained by Dave Rolsky &lt;autarch@urth.org&gt; and Christiaan Kras &lt;ckras@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, HTTP::Date, DateTime::TimeZone.</p>
