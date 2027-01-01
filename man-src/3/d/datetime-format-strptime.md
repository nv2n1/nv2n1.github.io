---
title: "DateTime::Format::Strptime(3)"
name: "datetime-format-strptime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-strptime/"
description: "DateTime::Format::Strptime – Parse and format strp and strf time patterns"
---

<p>DateTime::Format::Strptime – Parse and format strp and strf time patterns</p> <h2>VERSION</h2>
<p>version 1.80</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::Strptime;
    my $strp = DateTime::Format::Strptime-&gt;new(
        pattern   =&gt; '%T',
        locale    =&gt; 'en_AU',
        time_zone =&gt; 'Australia/Melbourne',
    );
    my $dt = $strp-&gt;parse_datetime('23:16:42');
    $strp-&gt;format_datetime($dt);
    # 23:16:42
    # Croak when things go wrong:
    my $strp = DateTime::Format::Strptime-&gt;new(
        pattern   =&gt; '%T',
        locale    =&gt; 'en_AU',
        time_zone =&gt; 'Australia/Melbourne',
        on_error  =&gt; 'croak',
    );
    # Do something else when things go wrong:
    my $strp = DateTime::Format::Strptime-&gt;new(
        pattern   =&gt; '%T',
        locale    =&gt; 'en_AU',
        time_zone =&gt; 'Australia/Melbourne',
        on_error  =&gt; \&amp;phone_police,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements most of <a href="/docs/linux/man/3-strptime/">strptime</a>(3), the POSIX function that is the reverse of <a href="/docs/linux/man/3-strftime/">strftime</a>(3), for &quot;DateTime&quot;. While &quot;strftime&quot; takes a &quot;DateTime&quot; and a pattern and returns a string, &quot;strptime&quot; takes a string and a pattern and returns the &quot;DateTime&quot; object associated.</p> <h2>METHODS</h2>
<p>This class offers the following methods.</p> <h3>DateTime::Format::Strptime-&gt;new(%args)</h3>
<p>This methods creates a new object. It accepts the following arguments:</p>
<ul> <li>pattern <p>This is the pattern to use for parsing. This is required.</p> </li> <li>strict <p>This is a boolean which disables or enables strict matching mode.</p> <p>By default, this module turns your pattern into a regex that will match anywhere in a string. So given the pattern &quot;%Y%m%d%H%M%S&quot; it will match a string like 20161214233712. However, this also means that a this pattern will match <b>any</b> string that contains 14 or more numbers! This behavior can be very surprising.</p> <p>If you enable strict mode, then the generated regex is wrapped in boundary checks of the form &quot;/(?:\A|\b)...(?:\b|\z_/)&quot;. These checks ensure that the pattern will only match when at the beginning or end of a string, or when it is separated by other text with a word boundary (&quot;\w&quot; versus &quot;\W&quot;).</p> <p>By default, strict mode is off. This is done for backwards compatibility. Future releases may turn it on by default, as it produces less surprising behavior in many cases.</p> <p>Because the default may change in the future, <b>you are strongly encouraged</b> <b>to explicitly set this when constructing all </b><b>&quot;DateTime::Format::Strptime&quot;</b><b></b> <b>objects</b>.</p> </li> <li>time_zone <p>The default time zone to use for objects returned from parsing.</p> </li> <li>zone_map <p>Some time zone abbreviations are ambiguous (e.g. PST, EST, EDT). By default, the parser will die when it parses an ambiguous abbreviation. You may specify a &quot;zone_map&quot; parameter as a hashref to map zone abbreviations however you like:</p>  <pre>    zone_map =&gt; { PST =&gt; '-0800', EST =&gt; '-0600' }
    </pre> <p>Note that you can also override non-ambiguous mappings if you want to as well.</p> </li> <li>locale <p>The locale to use for objects returned from parsing.</p> </li> <li>on_error <p>This can be one of 'undef' (the string, not an &quot;undef&quot;), 'croak', or a subroutine reference.</p> </li>
</ul> <ul> <li>'undef' <p>This is the default behavior. The module will return &quot;undef&quot; on errors. The error can be accessed using the &quot;$object-&gt;errmsg&quot; method. This is the ideal behaviour for interactive use where a user might provide an illegal pattern or a date that doesn't match the pattern.</p> </li> <li>'croak' <p>The module will croak with an error message on errors.</p> </li> <li>sub{...} or \&amp;subname <p>When given a code ref, the module will call that sub on errors. The sub receives two parameters: the object and the error message.</p> <p>If your sub does not die, then the formatter will continue on as if &quot;on_error&quot; was 'undef'.</p> </li>
</ul>  <h3>$strptime-&gt;parse_datetime($string)</h3>
<p>Given a string in the pattern specified in the constructor, this method will return a new &quot;DateTime&quot; object.</p>
<p>If given a string that doesn't match the pattern, the formatter will croak or return an empty list or &quot;undef&quot;, depending on the setting of &quot;on_error&quot; in the constructor.</p> <h3>$strptime-&gt;format_datetime($datetime)</h3>
<p>Given a &quot;DateTime&quot; object, this methods returns a string formatted in the object's format. This method is synonymous with &quot;DateTime&quot;'s strftime method.</p> <h3>$strptime-&gt;locale</h3>
<p>This method returns the locale passed to the object's constructor.</p> <h3>$strptime-&gt;pattern</h3>
<p>This method returns the pattern passed to the object's constructor.</p> <h3>$strptime-&gt;time_zone</h3>
<p>This method returns the time zone passed to the object's constructor.</p> <h3>$strptime-&gt;errmsg</h3>
<p>If the on_error behavior of the object is 'undef', you can retrieve error messages with this method so you can work out why things went wrong.</p> <h2>EXPORTS</h2>
<p>These subs are available as optional exports.</p> <h3>strptime( $strptime_pattern, $string )</h3>
<p>Given a pattern and a string this function will return a new &quot;DateTime&quot; object.</p> <h3>strftime( $strftime_pattern, $datetime )</h3>
<p>Given a pattern and a &quot;DateTime&quot; object this function will return a formatted string.</p> <h2>STRPTIME PATTERN TOKENS</h2>
<p>The following tokens are allowed in the pattern string for strptime (parse_datetime):</p>
<ul> <li>%% <p>The % character.</p> </li> <li>%a or %A <p>The weekday name according to the given locale, in abbreviated form or the full name.</p> </li> <li>%b or %B or %h <p>The month name according to the given locale, in abbreviated form or the full name.</p> </li> <li>%c <p>The datetime format according to the given locale.</p> <p>Note that this format can change without warning in new versions of DateTime::Locale. You should not use this pattern unless the string you are parsing was generated by using this pattern with DateTime <b>and</b> you are sure that this string was generated with the same version of DateTime::Locale that the parser is using.</p> </li> <li>%C <p>The century number (0-99).</p> </li> <li>%d or %e <p>The day of month (01-31). This will parse single digit numbers as well.</p> </li> <li>%D <p>Equivalent to %m/%d/%y. (This is the American style date, very confusing to non-Americans, especially since %d/%m/%y is widely used in Europe. The ISO 8601 standard pattern is %F.)</p> </li> <li>%F <p>Equivalent to %Y-%m-%d. (This is the ISO style date)</p> </li> <li>%g <p>The year corresponding to the ISO week number, but without the century (0-99).</p> </li> <li>%G <p>The 4-digit year corresponding to the ISO week number.</p> </li> <li>%H <p>The hour (00-23). This will parse single digit numbers as well.</p> </li> <li>%I <p>The hour on a 12-hour clock (1-12).</p> </li> <li>%j <p>The day number in the year (1-366).</p> </li> <li>%m <p>The month number (01-12). This will parse single digit numbers as well.</p> </li> <li>%M <p>The minute (00-59). This will parse single digit numbers as well.</p> </li> <li>%n <p>Arbitrary whitespace.</p> </li> <li>%N <p>Nanoseconds. For other sub-second values use &quot;%[number]N&quot;.</p> </li> <li>%p or %P <p>The equivalent of AM or PM according to the locale in use. See DateTime::Locale.</p> </li> <li>%r <p>Equivalent to %I:%M:%S %p.</p> </li> <li>%R <p>Equivalent to %H:%M.</p> </li> <li>%s <p>Number of seconds since the Epoch.</p> </li> <li>%S <p>The second (0-60; 60 may occur for leap seconds. See DateTime::LeapSecond).</p> </li> <li>%t <p>Arbitrary whitespace.</p> </li> <li>%T <p>Equivalent to %H:%M:%S.</p> </li> <li>%U <p>The week number with Sunday the first day of the week (0-53). The first Sunday of January is the first day of week 1.</p> </li> <li>%u <p>The weekday number (1-7) with Monday = 1. This is the &quot;DateTime&quot; standard.</p> </li> <li>%w <p>The weekday number (0-6) with Sunday = 0.</p> </li> <li>%W <p>The week number with Monday the first day of the week (0-53). The first Monday of January is the first day of week 1.</p> </li> <li>%x <p>The date format according to the given locale.</p> <p>Note that this format can change without warning in new versions of DateTime::Locale. You should not use this pattern unless the string you are parsing was generated by using this pattern with DateTime <b>and</b> you are sure that this string was generated with the same version of DateTime::Locale that the parser is using.</p> </li> <li>%X <p>The time format according to the given locale.</p> <p>Note that this format can change without warning in new versions of DateTime::Locale. You should not use this pattern unless the string you are parsing was generated by using this pattern with DateTime <b>and</b> you are sure that this string was generated with the same version of DateTime::Locale that the parser is using.</p> </li> <li>%y <p>The year within century (0-99). When a century is not otherwise specified (with a value for %C), values in the range 69-99 refer to years in the twentieth century (1969-1999); values in the range 00-68 refer to years in the twenty-first century (2000-2068).</p> </li> <li>%Y <p>A 4-digit year, including century (for example, 1991).</p> </li> <li>%z <p>An RFC-822/ISO 8601 standard time zone specification. (For example +1100) [See note below]</p> </li> <li>%Z <p>The timezone name. (For example EST -- which is ambiguous) [See note below]</p> </li> <li>%O <p>This extended token allows the use of Olson Time Zone names to appear in parsed strings. <b>NOTE</b>: This pattern cannot be passed to &quot;DateTime&quot;'s strftime() method, but can be passed to format_datetime().</p> </li>
</ul> <h2>AUTHOR EMERITUS</h2>
<p>This module was created by Rick Measham.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>perl, DateTime, DateTime::TimeZone, DateTime::Locale</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-datetime-format-strptime@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-Strptime/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-Strptime can be found at &lt;https://github.com/houseabsolute/DateTime-Format-Strptime&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Rick Measham &lt;rickm@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Christian Hansen &lt;chansen@cpan.org&gt;</li> <li>D. Ilmari Mannsåker &lt;ilmari.mannsaker@net-a-porter.com&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li> <li>key-amb &lt;yasutake.kiyoshi@gmail.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
