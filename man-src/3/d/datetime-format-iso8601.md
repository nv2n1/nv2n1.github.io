---
title: "DateTime::Format::ISO8601(3)"
name: "datetime-format-iso8601"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-iso8601/"
description: "DateTime::Format::ISO8601 – Parses ISO8601 formats"
---

<p>DateTime::Format::ISO8601 – Parses ISO8601 formats</p> <h2>VERSION</h2>
<p>version 0.19</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::ISO8601;
    my $datetime_str = '2020-07-25T11:32:31';
    my $dt = DateTime::Format::ISO8601-&gt;parse_datetime($datetime_str);
    say $dt;
    # This format is ambiguous and could be either a date or time, so use the
    # parse_time method.
    my $time_str = '113231';
    $dt = DateTime::Format::ISO8601-&gt;parse_time($time_str);
    say $dt;
    # or
    my $iso8601 = DateTime::Format::ISO8601-&gt;new;
    $dt = $iso8601-&gt;parse_datetime($datetime_str);
    say $dt;
    $dt = $iso8601-&gt;parse_time($time_str);
    say $dt;
    say DateTime::Format::ISO8601-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>Parses almost all ISO8601 date and time formats. ISO8601 time-intervals will be supported in a later release.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Constructors</h3>
<p><i>DateTime::Format::ISO8601-&gt;new( ... )</i></p>
<p>Accepts an optional hash.</p>

<pre>    my $iso8601 = DateTime::Format::ISO8601-&gt;new(
        base_datetime =&gt; $dt,
        cut_off_year  =&gt; 42,
        legacy_year   =&gt; 1,
    );
</pre>
<ul> <li>base_datetime <p>A &quot;DateTime&quot; object that will be used to fill in missing information from incomplete date/time formats.</p> <p>This key is optional.</p> </li> <li>cut_off_year <p>A integer representing the cut-off point between interpreting 2-digits years as 19xx or 20xx.</p>  <pre>    2-digit years &lt;  cut_off_year will be interpreted as 20xx
    2-digit years &gt;= cut_off_year will be untreated as 19xx
    </pre> <p>This key defaults to the value of &quot;DefaultCutOffYear&quot;.</p> </li> <li>legacy_year <p>A boolean value controlling if a 2-digit year is interpreted as being in the current century (unless a &quot;base_datetime&quot; is set) or if &quot;cut_off_year&quot; should be used to place the year in either 20xx or 19xx.</p> <p>If this is true, then the &quot;cut_off_year&quot; is used. If this is false, then the year is always interpreted as being in the current century.</p> <p>This key defaults to the value of &quot;DefaultLegacyYear&quot;.</p> </li>
</ul>
<p><i>$iso8601</i><i>-&gt;clone</i></p>
<p>Returns a replica of the given object.</p> <h3>Object Methods</h3>
<p><i>$iso8601</i><i>-&gt;base_datetime</i></p>
<p>Returns a &quot;DateTime&quot; object if a &quot;base_datetime&quot; has been set.</p>
<p><i>$iso8601</i><i>-&gt;set_base_datetime( object =&gt; </i><i>$object</i><i> )</i></p>
<p>Accepts a &quot;DateTime&quot; object that will be used to fill in missing information from incomplete date/time formats.</p>
<p><i>$iso8601</i><i>-&gt;cut_off_year</i></p>
<p>Returns a integer representing the cut-off point between interpreting 2-digits years as 19xx or 20xx.</p>
<p><i>$iso8601</i><i>-&gt;set_cut_off_year($int)</i></p>
<p>Accepts a integer representing the cut-off point between interpreting 2-digits years as 19xx or 20xx.</p>

<pre>    2-digit years &lt;  legacy_year will be interpreted as 20xx
    2-digit years &gt;= legacy_year will be interpreted as 19xx
</pre>
<p><i>$iso8601</i><i>-&gt;legacy_year</i></p>
<p>Returns a boolean value indicating the 2-digit year handling behavior.</p>
<p><i>$iso8601</i><i>-&gt;set_legacy_year($bool)</i></p>
<p>Accepts a boolean value controlling if a 2-digit year is interpreted as being in the current century (unless a &quot;base_datetime&quot; is set) or if &quot;cut_off_year&quot; should be used to place the year in either 20xx or 19xx.</p> <h3>Class Methods</h3>
<p><i>DateTime::Format::ISO8601-&gt;DefaultCutOffYear($int)</i></p>
<p>Accepts a integer representing the cut-off point for 2-digit years when calling &quot;parse_*&quot; as class methods and the default value for &quot;cut_off_year&quot; when creating objects. If called with no parameters this method will return the default value for &quot;cut_off_year&quot;.</p>
<p><i>DateTime::Format::ISO8601-&gt;DefaultLegacyYear($bool)</i></p>
<p>Accepts a boolean value controlling the legacy year behavior when calling &quot;parse_*&quot; as class methods and the default value for &quot;legacy_year&quot; when creating objects. If called with no parameters this method will return the default value for &quot;legacy_year&quot;.</p> <h3>Parser(s)</h3>
<p>These methods may be called as either class or object methods.</p>
<p><i>parse_datetime</i></p>
<p><i>parse_time</i></p>
<p>Please see the &quot;FORMATS&quot; section.</p> <h3>Formatter</h3>
<p>This may be called as either class or object method.</p>
<p><i>format_datetime($dt)</i></p>
<p>Formats the datetime in an ISO8601-compatible format. This differs from &quot;iso8601&quot; in DateTime by including nanoseconds/milliseconds and the correct timezone offset.</p> <h2>FORMATS</h2>
<p>There are 6 strings that can match against date only or time only formats. The &quot;parse_datetime&quot; method will attempt to match these ambiguous strings against date only formats. If you want to match against the time only formats use the &quot;parse_time&quot; method.</p> <h3>Conventions</h3>
<ul> <li>Expanded ISO8601 <p>These formats are supported with exactly 6 digits for the year. Support for a variable number of digits will be in a later release.</p> </li> <li>Precision <p>If a format doesn't include a year all larger time unit up to and including the year are filled in using the current date/time or [if set] the &quot;base_datetime&quot; object.</p> </li> <li>Fractional time <p>There is no limit on the expressed precision.</p> <p><b>Note:</b> sub-nanosecond times are truncated.</p> </li>
</ul> <h3>Supported via parse_datetime</h3>
<p>The supported formats are listed by the section of ISO 8601:2000(E) in which they appear.</p>
<p><i>5.2 Dates</i></p>
<dl> 
<dt>•</dt> 
<dd>5.2.1.1</dd>
</dl> <dl> 
<dt>YYYYMMDD</dt> 
 
<dt>YYYY-MM-DD</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.1.2</dd>
</dl> <dl> 
<dt>YYYY-MM</dt> 
 
<dt>YYYY</dt> 
 
<dt>YY</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.1.3</dd>
</dl> <dl> 
<dt>YYMMDD</dt> 
 
<dt>YY-MM-DD</dt> 
 
<dt>-YYMM</dt> 
 
<dt>-YY-MM</dt> 
 
<dt>-YY</dt> 
 
<dt>--MMDD</dt> 
 
<dt>--MM-DD</dt> 
 
<dt>--MM</dt> 
 
<dt>---DD</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.1.4</dd>
</dl> <dl> 
<dt>+[YY]YYYYMMDD</dt> 
 
<dt>+[YY]YYYY-MM-DD</dt> 
 
<dt>+[YY]YYYY-MM</dt> 
 
<dt>+[YY]YYYY</dt> 
 
<dt>+[YY]YY</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.2.1</dd>
</dl> <dl> 
<dt>YYYYDDD</dt> 
 
<dt>YYYY-DDD</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.2.2</dd>
</dl> <dl> 
<dt>YYDDD</dt> 
 
<dt>YY-DDD</dt> 
 
<dt>-DDD</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.2.3</dd>
</dl> <dl> 
<dt>+[YY]YYYYDDD</dt> 
 
<dt>+[YY]YYYY-DDD</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.3.1</dd>
</dl> <dl> 
<dt>YYYYWwwD</dt> 
 
<dt>YYYY-Www-D</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.3.2</dd>
</dl> <dl> 
<dt>YYYYWww</dt> 
 
<dt>YYYY-Www</dt> 
 
<dt>YYWwwD</dt> 
 
<dt>YY-Www-D</dt> 
 
<dt>YYWww</dt> 
 
<dt>YY-Www</dt> 
 
<dt>-YWwwD</dt> 
 
<dt>-Y-Www-D</dt> 
 
<dt>-YWww</dt> 
 
<dt>-Y-Www</dt> 
 
<dt>-WwwD</dt> 
 
<dt>-Www-D</dt> 
 
<dt>-Www</dt> 
 
<dt>-W-D</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.2.3.4</dd>
</dl> <dl> 
<dt>+[YY]YYYYWwwD</dt> 
 
<dt>+[YY]YYYY-Www-D</dt> 
 
<dt>+[YY]YYYYWww</dt> 
 
<dt>+[YY]YYYY-Www</dt> 

</dl> 
<p><i>5.3 Time of Day</i></p>
<ul> <li>5.3.1.1 - 5.3.1.3 <p>Values can optionally be prefixed with 'T'.</p> </li> <li>5.3.1.1</li>
</ul> <dl> 
<dt>hh:mm:ss</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.3.1.2</dd>
</dl> <dl> 
<dt>hh:mm</dt> 

</dl> 
<ul> <li>5.3.1.3 - 5.3.1.4 <p>fractional (decimal) separator maybe either ',' or '.'</p> </li> <li>5.3.1.3</li>
</ul> <dl> 
<dt>hhmmss,ss</dt> 
 
<dt>hh:mm:ss,ss</dt> 
 
<dt>hhmm,mm</dt> 
 
<dt>hh:mm,mm</dt> 
 
<dt>hh,hh</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.3.1.4</dd>
</dl> <dl> 
<dt>-mm:ss</dt> 
 
<dt>-mmss,s</dt> 
 
<dt>-mm:ss,s</dt> 
 
<dt>-mm,m</dt> 
 
<dt>--ss,s</dt> 

</dl> 
<ul> <li>5.3.3 - 5.3.4.2 <p>Values can optionally be prefixed with 'T'.</p> </li> <li>5.3.3</li>
</ul> <dl> 
<dt>hhmmssZ</dt> 
 
<dt>hh:mm:ssZ</dt> 
 
<dt>hhmmZ</dt> 
 
<dt>hh:mmZ</dt> 
 
<dt>hhZ</dt> 
 
<dt>hhmmss.ssZ</dt> 
 
<dt>hh:mm:ss.ssZ</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.3.4.2</dd>
</dl> <dl> 
<dt>hhmmss[+-]hhmm</dt> 
 
<dt>hh:mm:ss[+-]hh:mm</dt> 
 
<dt>hhmmss[+-]hh</dt> 
 
<dt>hh:mm:ss[+-]hh</dt> 
 
<dt>hhmmss.ss[+-]hhmm</dt> 
 
<dt>hh:mm:ss.ss[+-]hh:mm</dt> 

</dl> 
<p><i>5.4 Combinations of date and time of day</i></p>
<dl> 
<dt>•</dt> 
<dd>5.4.1</dd>
</dl> <dl> 
<dt>YYYYMMDDThhmmss</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss</dt> 
 
<dt>YYYYMMDDThhmmssZ</dt> 
 
<dt>YYYY-MM-DDThh:mm:ssZ</dt> 
 
<dt>YYYYMMDDThhmmss[+-]hhmm</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss[+-]hh:mm</dt> 
 
<dt>YYYYMMDDThhmmss[+-]hh</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss[+-]hh</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.4.2</dd>
</dl> <dl> 
<dt>YYYYMMDDThhmmss.ss</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss.ss</dt> 
 
<dt>YYYYMMDDThhmmss.ss[+-]hh</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss.ss[+-]hh</dt> 
 
<dt>YYYYMMDDThhmmss.ss[+-]hhmm</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss.ss[+-]hh:mm</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.4.3 <p>Support for this section is not complete.</p> </dd>
</dl> <dl> 
<dt>YYYYMMDDThhmm</dt> 
 
<dt>YYYY-MM-DDThh:mm</dt> 
 
<dt>YYYYMMDDThhmmZ</dt> 
 
<dt>YYYY-MM-DDThh:mmZ</dt> 
 
<dt>YYYYDDDThhmm</dt> 
 
<dt>YYYY-DDDThh:mm</dt> 
 
<dt>YYYYDDDThhmmZ</dt> 
 
<dt>YYYY-DDDThh:mmZ</dt> 
 
<dt>YYYYWwwDThhmm[+-]hhmm</dt> 
 
<dt>YYYY-Www-DThh:mm[+-]hh</dt> 

</dl> 
<p><i>5.5 Time-Intervals</i></p>
<p>These are not currently supported</p> <h3>Supported via parse_time</h3>
<p><i>5.3.1.1 - 5.3.1.3</i></p>
<p>Values can optionally be prefixed with 'T'.</p>
<dl> 
<dt>•</dt> 
<dd>5.3.1.1</dd>
</dl> <dl> 
<dt>hhmmss</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.3.1.2</dd>
</dl> <dl> 
<dt>hhmm</dt> 
 
<dt>hh</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>5.3.1.4</dd>
</dl> <dl> 
<dt>-mmss</dt> 
 
<dt>-mm</dt> 
 
<dt>--ss</dt> 

</dl>  <h2>STANDARDS DOCUMENT</h2> <h3>Title</h3>
<pre>    ISO8601:2000(E)
    Data elements and interchange formats - information exchange -
    Representation of dates and times
    Second edition 2000-12-15
</pre> <h3>Reference Number</h3>
<pre>    ISO/TC 154 N 362
</pre> <h2>CREDITS</h2>
<p>Iain 'Spoon' Truskett (SPOON) who wrote DateTime::Format::Builder. That has grown into <i>The Vacuum Energy Powered </i><i>&quot;Swiss Army&quot;</i><i> Katana</i> of date and time parsing. This module was inspired by and conceived in honor of Iain's work.</p>
<p>Tom Phoenix (PHOENIX) and PDX.pm for helping me solve the ISO week conversion bug. Not by fixing the code but motivation me to fix it so I could participate in a game of &quot;Zendo&quot;.</p>
<p>Jonathan Leffler (JOHNL) for reporting a test bug.</p>
<p>Kelly McCauley for a patch to add 8 missing formats.</p>
<p>Alasdair Allan (AALLAN) for complaining about excessive test execution time.</p>
<p>Everyone at the DateTime &quot;Asylum&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>DateTime</li> <li>DateTime::Format::Builder</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-ISO8601/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-ISO8601 can be found at &lt;https://github.com/houseabsolute/DateTime-Format-ISO8601&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Joshua Hoblitt &lt;josh@hoblitt.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Doug Bell &lt;doug@preaction.me&gt;</li> <li>joe &lt;draxil@gmail.com&gt;</li> <li>Liam Widdowson &lt;lbw@telstra.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li> <li>Timothy Legge &lt;timlegge@gmail.com&gt;</li> <li>William Ricker &lt;bill.n1vux@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Joshua Hoblitt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
