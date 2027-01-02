---
title: "Time::Clock(3)"
name: "time-clock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-clock/"
description: "Time::Clock – Twenty-four hour clock object with nanosecond precision."
---

<p>Time::Clock – Twenty-four hour clock object with nanosecond precision.</p> <h2>SYNOPSIS</h2>
<pre><code>  $t = Time::Clock-&gt;new(hour =&gt; 12, minute =&gt; 34, second =&gt; 56);
  print $t-&gt;as_string; # 12:34:56
  $t-&gt;parse('8pm');
  print "$t"; # 20:00:00
  print $t-&gt;format('%I:%M %p'); # 08:00 PM
  $t-&gt;add(minutes =&gt; 15, nanoseconds =&gt; 123000000);
  print $t-&gt;as_string; # 20:15:00.123
  $t-&gt;subtract(hours =&gt; 30);
  print $t-&gt;as_string; # 14:15:00.123
  ...</code></pre><h2>DESCRIPTION</h2>
<p>A Time::Clock object is a twenty-four hour clock with nanosecond precision and wrap-around. It is a clock only; it has absolutely no concept of dates. Vagaries of date/time such as leap seconds and daylight savings time are unsupported.</p>
<p>When a Time::Clock object hits 23:59:59.999999999 and at least one more nanosecond is added, it will wrap around to 00:00:00.000000000. This works in reverse when time is subtracted.</p>
<p>Time::Clock objects automatically stringify to a user-definable format.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_format FORMAT</b></dt> 
<dd>Set the default format used by the as_string method for all objects of this class. Defaults to &quot;%H:%M:%S%n&quot;. See the documentation for the format method for a complete list of format specifiers. <p>Note that this method may also be called as an object method, in which case it sets the default format for the individual object only.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new Time::Clock object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name. Example:  <pre>    $t = Time::Clock-&gt;new(hour =&gt; 12, minute =&gt; 34, second =&gt; 56);
    </pre> <p>If a single argument is passed to new, it is equivalent to calling the parse method. That is, this:</p>  <pre>    $t = Time::Clock-&gt;new('12:34:56');
    </pre> <p>is equivalent to this:</p>  <pre>    $t = Time::Clock-&gt;new;
    $t-&gt;parse('12:34:56');
    </pre> <p>Returns the newly constructed Time::Clock object.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>add PARAMS</b></dt> 
<dd>Add the time specified by PARAMS to the clock. Valid PARAMS are:</dd>
</dl> <dl> 
<dt>&quot;hours INT&quot;</dt> 
<dd>An integer number of hours.</dd> 
<dt>&quot;minutes INT&quot;</dt> 
<dd>An integer number of minutes.</dd> 
<dt>&quot;seconds INT&quot;</dt> 
<dd>An integer number of seconds.</dd> 
<dt>&quot;nanoseconds INT&quot;</dt> 
<dd>An integer number of nanoseconds.</dd>
</dl> <p>If the amount of time added is large enough, the clock will wrap around from 23:59:59.999999999 to 00:00:00.000000000 as needed.</p> <dl> 
<dt><b>ampm AM/PM</b></dt> 
<dd>Get or set the AM/PM attribute of the clock. Valid values of AM/PM must contain the letters &quot;AM&quot; or &quot;PM&quot; (case-insensitive), optionally followed by periods. <p>A clock whose hour is greater than 12 cannot be set to AM. Any attempt to do so will cause a fatal error.</p> <p>Setting a clock whose hour is less than 12 to PM will cause its hour to be increased by 12. Example:</p>  <pre>    $t = Time::Clock-&gt;new('8:00');
    print $t-&gt;as_string; # 08:00:00
    $t-&gt;ampm('PM');
    print $t-&gt;as_string; # 20:00:00
    </pre> <p>Return the string &quot;AM&quot; if the hour is less than 12, &quot;PM&quot; otherwise.</p> </dd> 
<dt><b>as_integer_seconds</b></dt> 
<dd>Returns the integer number of seconds since 00:00:00.</dd> 
<dt><b>as_string</b></dt> 
<dd>Returns a string representation of the clock, formatted according to the clock object's default_format.</dd> 
<dt><b>default_format FORMAT</b></dt> 
<dd>Set the default format used by the as_string method for this object. Defaults to &quot;%H:%M:%S%n&quot;. See the documentation for the format method for a complete list of format specifiers. <p>Note that this method may also be called as a class method, in which case it sets the default format all objects of this class.</p> </dd> 
<dt><b>format FORMAT</b></dt> 
<dd>Returns the clock value formatted according to the FORMAT string containing &quot;%&quot;-prefixed format specifiers. Valid format specifiers are:</dd>
</dl> <dl> 
<dt>%H</dt> 
<dd>The hour as a two-digit, zero-padded integer using a 24-hour clock (range 00 to 23).</dd> 
<dt>%I</dt> 
<dd>The hour as a two-digit, zero-padded integer using a 12-hour clock (range 01 to 12).</dd> 
<dt>%i</dt> 
<dd>The hour as an integer using a 12-hour clock (range 1 to 12).</dd> 
<dt>%k</dt> 
<dd>The hour as an integer using a 24-hour clock (range 0 to 23).</dd> 
<dt>%M</dt> 
<dd>The minute as a two-digit, zero-padded integer (range 00 to 59).</dd> 
<dt>%n</dt> 
<dd>If the clock has a non-zero nanosecond value, then this format produces a decimal point followed by the fractional seconds up to and including the last non-zero digit. If no nanosecond value is defined, or if it is zero, then this format produces an empty string. Examples:  <pre>    $t = Time::Clock-&gt;new('12:34:56');
    print $t-&gt;format('%H:%M:%S%n'); # 12:34:56
    $t-&gt;nanosecond(0);
    print $t-&gt;format('%H:%M:%S%n'); # 12:34:56
    $t-&gt;nanosecond(123000000);
    print $t-&gt;format('%H:%M:%S%n'); # 12:34:56.123
    </pre> </dd> 
<dt>&quot;%[1-9]n&quot;</dt> 
<dd>If the clock has a defined nanosecond value, then this format produces a decimal point followed by the specified number of digits of fractional seconds (1-9). Examples:  <pre>    $t = Time::Clock-&gt;new('12:34:56');
    print $t-&gt;format('%H:%M:%S%4n'); # 12:34:56
    $t-&gt;nanosecond(0);
    print $t-&gt;format('%H:%M:%S%4n'); # 12:34:56.0000
    $t-&gt;nanosecond(123000000);
    print $t-&gt;format('%H:%M:%S%4n'); # 12:34:56.1230
    </pre> </dd> 
<dt>%N</dt> 
<dd>Nanoseconds as a nine-digit, zero-padded integer (range 000000000 to 999999999)</dd> 
<dt>&quot;%[1-9]N&quot;</dt> 
<dd>Fractional seconds as a one- to nine-digit, zero-padded integer. Examples:  <pre>    $t = Time::Clock-&gt;new('12:34:56');
    print $t-&gt;format('%H:%M:%S.%4N'); # 12:34:56.0000
    $t-&gt;nanosecond(123000000);
    print $t-&gt;format('%H:%M:%S.%6N'); # 12:34:56.123000
    $t-&gt;nanosecond(123000000);
    print $t-&gt;format('%H:%M:%S.%2N'); # 12:34:56.12
    </pre> </dd> 
<dt>%p</dt> 
<dd>Either &quot;AM&quot; or &quot;PM&quot; according to the value return by the ampm method.</dd> 
<dt>%P</dt> 
<dd>Like %p but lowercase: &quot;am&quot; or &quot;pm&quot;</dd> 
<dt>%S</dt> 
<dd>The second as a two-digit, zero-padded integer (range 00 to 61).</dd> 
<dt>%s</dt> 
<dd>The integer number of seconds since 00:00:00.</dd> 
<dt>%T</dt> 
<dd>The time in 24-hour notation (%H:%M:%S).</dd> 
<dt>&quot;%%&quot;</dt> 
<dd>A literal &quot;%&quot; character.</dd>
</dl> 
<dl> 
<dt><b>hour INT</b></dt> 
<dd>Get or set the hour of the clock. INT must be an integer from 0 to 23.</dd> 
<dt><b>minute INT</b></dt> 
<dd>Get or set the minute of the clock. INT must be an integer from 0 to 59.</dd> 
<dt><b>nanosecond INT</b></dt> 
<dd>Get or set the nanosecond of the clock. INT must be an integer from 0 to 999999999.</dd> 
<dt><b>parse STRING</b></dt> 
<dd>Set the clock time by parsing STRING. The invoking object is returned. <p>Valid string values contain an hour with optional minutes, seconds, fractional seconds, and AM/PM string. There should be a colon (&quot;:&quot;) between hours, minutes, and seconds, and a decimal point (&quot;.&quot;) between the seconds and fractional seconds. Fractional seconds may contain up to 9 digits. The AM/PM string is case-insensitive and may have periods after each letter.</p> <p>The string &quot;now&quot; will initialize the clock object with the current (local) time. If the Time::HiRes module is installed, this time will have fractional seconds.</p> <p>A time value with an hour of 24 and zero minutes, seconds, and nanoseconds is also accepted by this method.</p> <p>Here are some examples of valid time strings:</p>  <pre>    12:34:56.123456789
    12:34:56.123 PM
    24:00
    8:30pm
    6 A.m.
    now
    </pre> </dd> 
<dt><b>second INT</b></dt> 
<dd>Get or set the second of the clock. INT must be an integer from 0 to 59.</dd> 
<dt><b>subtract PARAMS</b></dt> 
<dd>Subtract the time specified by PARAMS from the clock. Valid PARAMS are:</dd>
</dl> <dl> 
<dt>&quot;hours INT&quot;</dt> 
<dd>An integer number of hours.</dd> 
<dt>&quot;minutes INT&quot;</dt> 
<dd>An integer number of minutes.</dd> 
<dt>&quot;seconds INT&quot;</dt> 
<dd>An integer number of seconds.</dd> 
<dt>&quot;nanoseconds INT&quot;</dt> 
<dd>An integer number of nanoseconds.</dd>
</dl> <p>If the amount of time subtracted is large enough, the clock will wrap around from 00:00:00.000000000 to 23:59:59.999999999 as needed.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
