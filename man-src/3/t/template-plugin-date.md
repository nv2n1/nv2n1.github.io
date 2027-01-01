---
title: "Template::Plugin::Date(3)"
name: "template-plugin-date"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-date/"
description: "Template::Plugin::Date – Plugin to generate formatted date strings"
---

<p>Template::Plugin::Date – Plugin to generate formatted date strings</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE date %]
    # use current time and default format
    [% date.format %]
    # specify time as seconds since epoch
    # or as a 'h:m:s d-m-y' or 'y-m-d h:m:s' string
    [% date.format(960973980) %]
    [% date.format('4:20:36 21/12/2000') %]
    [% date.format('2000/12/21 4:20:36') %]
    # specify format
    [% date.format(mytime, '%H:%M:%S') %]
    # specify locale
    [% date.format(date.now, '%a %d %b %y', 'en_GB') %]
    # named parameters
    [% date.format(mytime, format = '%H:%M:%S') %]
    [% date.format(locale = 'en_GB') %]
    [% date.format(time       = date.now,
                   format     = '%H:%M:%S',
                   locale     = 'en_GB'
                   use_offset = 1) %]
    # specify default format to plugin
    [% USE date(format = '%H:%M:%S', locale = 'de_DE') %]
    [% date.format %]
    ...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Date&quot; plugin provides an easy way to generate formatted time and date strings by delegating to the &quot;POSIX&quot; strftime() routine.</p>
<p>The plugin can be loaded via the familiar USE directive.</p>

<pre>    [% USE date %]
</pre>
<p>This creates a plugin object with the default name of '&quot;date&quot;'. An alternate name can be specified as such:</p>

<pre>    [% USE myname = date %]
</pre>
<p>The plugin provides the format() method which accepts a time value, a format string and a locale name. All of these parameters are optional with the current system time, default format ('&quot;%H:%M:%S %d-%b-%Y&quot;') and current locale being used respectively, if undefined. Default values for the time, format and/or locale may be specified as named parameters in the &quot;USE&quot; directive.</p>

<pre>    [% USE date(format = '%a %d-%b-%Y', locale = 'fr_FR') %]
</pre>
<p>When called without any parameters, the format() method returns a string representing the current system time, formatted by strftime() according to the default format and for the default locale (which may not be the current one, if locale is set in the &quot;USE&quot; directive).</p>

<pre>    [% date.format %]
</pre>
<p>The plugin allows a time/date to be specified as seconds since the epoch, as is returned by time().</p>

<pre>    File last modified: [% date.format(filemod_time) %]
</pre>
<p>The time/date can also be specified as a string of the form &quot;h:m:s d/m/y&quot; or &quot;y/m/d h:m:s&quot;. Any of the characters : / - or space may be used to delimit fields.</p>

<pre>    [% USE day = date(format =&gt; '%A', locale =&gt; 'en_GB') %]
    [% day.format('4:20:00 9-13-2000') %]
</pre>
<p>Output:</p>

<pre>    Tuesday
</pre>
<p>A format string can also be passed to the format() method, and a locale specification may follow that.</p>

<pre>    [% date.format(filemod, '%d-%b-%Y') %]
    [% date.format(filemod, '%d-%b-%Y', 'en_GB') %]
</pre>
<p>A fourth parameter allows you to force output in GMT, in the case of seconds-since-the-epoch input:</p>

<pre>    [% date.format(filemod, '%d-%b-%Y', 'en_GB', 1) %]
</pre>
<p>Note that in this case, if the local time is not GMT, then also specifying '%Z' (time zone) in the format parameter will lead to an extremely misleading result.</p>
<p>To maintain backwards compatibility, using the %z placeholder in the format string (to output the UTC offset) currently requires the &quot;use_offset&quot; parameter to be set to a true value. This can also be passed as the fifth parameter to format (but the former will probably be clearer).</p>
<p>Any or all of these parameters may be named. Positional parameters should always be in the order &quot;($time, $format, $locale)&quot;.</p>

<pre>    [% date.format(format =&gt; '%H:%M:%S') %]
    [% date.format(time =&gt; filemod, format =&gt; '%H:%M:%S') %]
    [% date.format(mytime, format =&gt; '%H:%M:%S') %]
    [% date.format(mytime, format =&gt; '%H:%M:%S', locale =&gt; 'fr_FR') %]
    [% date.format(mytime, format =&gt; '%H:%M:%S', gmt =&gt; 1) %]
    ...etc...
</pre>
<p>The now() method returns the current system time in seconds since the epoch.</p>

<pre>    [% date.format(date.now, '%A') %]
</pre>
<p>The calc() method can be used to create an interface to the &quot;Date::Calc&quot; module (if installed on your system).</p>

<pre>    [% calc = date.calc %]
    [% calc.Monday_of_Week(22, 2001).join('/') %]
</pre>
<p>The manip() method can be used to create an interface to the &quot;Date::Manip&quot; module (if installed on your system).</p>

<pre>    [% manip = date.manip %]
    [% manip.UnixDate(&quot;Noon Yesterday&quot;,&quot;%Y %b %d %H:%M&quot;) %]
</pre> <h2>AUTHORS</h2>
<p>Thierry-Michel Barral wrote the original plugin.</p>
<p>Andy Wardley provided some minor fixups/enhancements, a test script and documentation.</p>
<p>Mark D. Mills cloned &quot;Date::Manip&quot; from the &quot;Date::Calc&quot; sub-plugin.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2022 Thierry-Michel Barral, Andy Wardley.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, POSIX</p>
