---
title: "Time::Moment::Adjusters(3)"
name: "time-moment-adjusters"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-moment-adjusters/"
description: "Time::Moment::Adjusters – Adjusters for Time::Moment"
---

<p>Time::Moment::Adjusters – Adjusters for Time::Moment</p> <h2>SYNOPSIS</h2>
<pre><code>    $adjuster = NextDayOfWeek($day);
    $adjuster = NextOrSameDayOfWeek($day);
    
    $adjuster = PreviousDayOfWeek($day);
    $adjuster = PreviousOrSameDayOfWeek($day);
    $adjuster = NearestDayOfWeek($day);
    
    $adjuster = FirstDayOfWeekInMonth($day);
    $adjuster = LastDayOfWeekInMonth($day);
    
    $adjuster = NthDayOfWeekInMonth($ordinal, $day);
    
    $adjuster = WesternEasterSunday();
    $adjuster = OrthodoxEasterSunday();
    
    $adjuster = NearestMinuteInterval($interval);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Time::Moment::Adjusters&quot; provides adjusters. An adjuster is a CODE reference invoked with an instance of Time::Moment and is expected to return an instance of Time::Moment.</p> <h2>FUNCTIONS</h2> <h3>NextDayOfWeek</h3>
<pre>    $adjuster = NextDayOfWeek($day);
</pre>
<p>The $adjuster adjusts the date to the next occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday] that is after the date.</p> <h3>NextOrSameDayOfWeek</h3>
<pre>    $adjuster = NextOrSameDayOfWeek($day);
</pre>
<p>The $adjuster adjusts the date to the next occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday]. If the date already falls on the given <i>day</i> of the week it's unaltered.</p> <h3>PreviousDayOfWeek</h3>
<pre>    $adjuster = PreviousDayOfWeek($day);
</pre>
<p>The $adjuster adjusts the date to the previous occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday] that is before the date.</p> <h3>PreviousOrSameDayOfWeek</h3>
<pre>    $adjuster = PreviousOrSameDayOfWeek($day);
</pre>
<p>The $adjuster adjusts the date to the previous occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday]. If the date already falls on the given <i>day</i> of the week it's unaltered.</p> <h3>NearestDayOfWeek</h3>
<pre>    $adjuster = NearestDayOfWeek($day);
</pre>
<p>The $adjuster adjusts the date to the nearest occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday].</p> <h3>FirstDayOfWeekInMonth</h3>
<pre>    $adjuster = FirstDayOfWeekInMonth($day);
</pre>
<p>The $adjuster adjusts the date to the first occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday] within the month.</p> <h3>LastDayOfWeekInMonth</h3>
<pre>    $adjuster = LastDayOfWeekInMonth($day);
</pre>
<p>The $adjuster adjusts the date to the last occurrence of the given <i>day</i> of the week [1=Monday, 7=Sunday] within the month.</p> <h3>NthDayOfWeekInMonth</h3>
<pre>    $adjuster = NthDayOfWeekInMonth($ordinal, $day);
</pre>
<p>The $adjuster adjusts the date to the given <i>ordinal</i> <i>day</i> of the week within the month.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>ordinal</dt> 
<dd>The <i>ordinal</i> of the week within the month [-4, -1] ∪ [1, 4].</dd> 
<dt>day</dt> 
<dd>The <i>day</i> of the week [1=Monday, 7=Sunday].</dd>
</dl> <h3>WesternEasterSunday</h3>
<pre>    $adjuster = WesternEasterSunday();
</pre>
<p>The $adjuster adjusts the date to the Western Easter Sunday. The Western computus is based on the Gregorian calendar.</p> <h3>OrthodoxEasterSunday</h3>
<pre>    $adjuster = OrthodoxEasterSunday();
</pre>
<p>The $adjuster adjusts the date to the Orthodox Easter Sunday. The Orthodox computus is based on the Julian calendar with the Julian date converted to the equivalent Gregorian date.</p> <h3>NearestMinuteInterval</h3>
<pre>    $adjuster = NearestMinuteInterval($interval);
</pre>
<p>The $adjuster adjusts the time of day to the nearest minute of the given minute <i>interval</i> [1, 1440].</p>
<p>Given an minute interval of 30:</p>

<pre>    T10:14:59 =&gt; T10:00:00
    T10:15:00 =&gt; T10:30:00
    T10:29:59 =&gt; T10:30:00
    T23:55:00 =&gt; T00:00:00 (midnight of the following day)
</pre> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2017 by Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
