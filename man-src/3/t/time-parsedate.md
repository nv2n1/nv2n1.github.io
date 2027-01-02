---
title: "Time::ParseDate(3)"
name: "time-parsedate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-parsedate/"
description: "Time::ParseDate – date parsing both relative and absolute"
---

<p>Time::ParseDate -- date parsing both relative and absolute</p> <h2>SYNOPSIS</h2>
<pre><code>        use Time::ParseDate;
        $seconds_since_jan1_1970 = parsedate("12/11/94 2pm", NO_RELATIVE =&gt; 1)
        $seconds_since_jan1_1970 = parsedate("12/11/94 2pm", %options)</code></pre><h2>OPTIONS</h2>
<p>Date parsing can also use options. The options are as follows:</p>

<pre>        FUZZY   -&gt; it's okay not to parse the entire date string
        NOW     -&gt; the &quot;current&quot; time for relative times (defaults to time())
        ZONE    -&gt; local timezone (defaults to $ENV{TZ})
        WHOLE   -&gt; the whole input string must be parsed
        GMT     -&gt; input time is assumed to be GMT, not localtime
        UK      -&gt; prefer UK style dates (dd/mm over mm/dd)
        DATE_REQUIRED -&gt; do not default the date
        TIME_REQUIRED -&gt; do not default the time
        NO_RELATIVE -&gt; input time is not relative to NOW
        TIMEFIRST -&gt; try parsing time before date [not default]
        PREFER_PAST -&gt; when year or day of week is ambiguous, assume past
        PREFER_FUTURE -&gt; when year or day of week is ambiguous, assume future
        SUBSECOND -&gt; parse fraction seconds
        VALIDATE -&gt; only accept normal values for HHMMSS, YYMMDD.  Otherwise
                days like -1 might give the last day of the previous month.
</pre> <h2>DATE FORMATS RECOGNIZED</h2> <h3>Absolute date formats</h3>
<pre>        Dow, dd Mon yy
        Dow, dd Mon yyyy
        Dow, dd Mon
        dd Mon yy
        dd Mon yyyy
        Month day{st,nd,rd,th}, year
        Month day{st,nd,rd,th}
        Mon dd yyyy
        yyyy/mm/dd
        yyyy-mm-dd      (usually the best date specification syntax)
        yyyy/mm
        mm/dd/yy
        mm/dd/yyyy
        mm/yy
        yy/mm      (only if year &gt; 12, or &gt; 31 if UK)
        yy/mm/dd   (only if year &gt; 12 and day &lt; 32, or year &gt; 31 if UK)
        dd/mm/yy   (only if UK, or an invalid mm/dd/yy or yy/mm/dd)
        dd/mm/yyyy (only if UK, or an invalid mm/dd/yyyy)
        dd/mm      (only if UK, or an invalid mm/dd)
</pre> <h3>Relative date formats:</h3>
<pre>        count &quot;days&quot;
        count &quot;weeks&quot;
        count &quot;months&quot;
        count &quot;years&quot;
        Dow &quot;after next&quot;
        Dow &quot;before last&quot;
        Dow                     (requires PREFER_PAST or PREFER_FUTURE)
        &quot;next&quot; Dow
        &quot;tomorrow&quot;
        &quot;today&quot;
        &quot;yesterday&quot;
        &quot;last&quot; dow
        &quot;last week&quot;
        &quot;now&quot;
        &quot;now&quot; &quot;+&quot; count units
        &quot;now&quot; &quot;-&quot; count units
        &quot;+&quot; count units         
        &quot;-&quot; count units
        count units &quot;ago&quot;
</pre> <h3>Absolute time formats:</h3>
<pre>        hh:mm:ss[.ddd] 
        hh:mm 
        hh:mm[AP]M
        hh[AP]M
        hhmmss[[AP]M] 
        &quot;noon&quot;
        &quot;midnight&quot;
</pre> <h3>Relative time formats:</h3>
<pre>        count &quot;minutes&quot;         (count can be franctional &quot;1.5&quot; or &quot;1 1/2&quot;)
        count &quot;seconds&quot;
        count &quot;hours&quot;
        &quot;+&quot; count units
        &quot;+&quot; count
        &quot;-&quot; count units
        &quot;-&quot; count
        count units &quot;ago&quot;
</pre> <h3>Timezone formats:</h3>
<pre>        [+-]dddd
        GMT[+-]d+
        [+-]dddd (TZN)
        TZN
</pre> <h3>Special formats:</h3>
<pre>        [ d]d/Mon/yyyy:hh:mm:ss [[+-]dddd]
        yy/mm/dd.hh:mm
</pre> <h2>DESCRIPTION</h2>
<p>This module recognizes the above date/time formats. Usually a date and a time are specified. There are numerous options for controlling what is recognized and what is not.</p>
<p>The return code is always the time in seconds since January 1st, 1970 or undef if it was unable to parse the time.</p>
<p>If a timezone is specified it must be after the time. Year specifications can be tacked onto the end of absolute times.</p>
<p>If parsedate() is called from array context, then it will return two elements. On successful parses, it will return the seconds and what remains of its input string. On unsuccessful parses, it will return &quot;undef&quot; and an error string.</p> <h2>EXAMPLES</h2>
<pre>        $seconds = parsedate(&quot;Mon Jan  2 04:24:27 1995&quot;);
        $seconds = parsedate(&quot;Tue Apr 4 00:22:12 PDT 1995&quot;);
        $seconds = parsedate(&quot;04.04.95 00:22&quot;, ZONE =&gt; PDT);
        $seconds = parsedate(&quot;Jan 1 1999 11:23:34.578&quot;, SUBSECOND =&gt; 1);
        $seconds = parsedate(&quot;122212 950404&quot;, ZONE =&gt; PDT, TIMEFIRST =&gt; 1);
        $seconds = parsedate(&quot;+3 secs&quot;, NOW =&gt; 796978800);
        $seconds = parsedate(&quot;2 months&quot;, NOW =&gt; 796720932);
        $seconds = parsedate(&quot;last Tuesday&quot;);
        $seconds = parsedate(&quot;Sunday before last&quot;);
        ($seconds, $remaining) = parsedate(&quot;today is the day&quot;);
        ($seconds, $error) = parsedate(&quot;today is&quot;, WHOLE=&gt;1);
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>David Muir Sharnoff</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-Time-ParseDate@rt.cpan.org|mailto:bug-Time-ParseDate@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=Time-ParseDate&gt;.
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 1996-2010 David Muir Sharnoff. Copyright (C) 2011 Google, Inc. Copyright (C) 2026 Best Practical Solutions, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
