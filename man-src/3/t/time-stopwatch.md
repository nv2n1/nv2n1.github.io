---
title: "Time::Stopwatch(3)"
name: "time-stopwatch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-stopwatch/"
description: "Time::Stopwatch – Use tied scalars as timers"
---

<p>Time::Stopwatch – Use tied scalars as timers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::Stopwatch;
    tie my $timer, 'Time::Stopwatch';
    do_something();
    print "Did something in $timer seconds.\n";
    my @times = map {
        $timer = 0;
        do_something_else();
        $timer;
    } 1 .. 5;</code></pre><h2>DESCRIPTION</h2>
<p>The Time::Stopwatch module provides a convenient interface to timing functions through tied scalars. From the point of view of the user, scalars tied to the module simply increase their value by one every second.</p>
<p>Using the module should mostly be obvious from the synopsis. You can provide an initial value for the timers either by assigning to them or by passing the value as a third argument to <b>tie()</b>.</p>
<p>If you have the module Time::HiRes installed, the timers created by Time::Stopwatch will automatically count fractional seconds. Do <i>not</i> assume that the values of the timers are always integers. You may test the constant &quot;Time::Stopwatch::HIRES&quot; to find out whether high resolution timing is enabled.</p> <h3>A note on timing short intervals</h3>
<p>Time::Stopwatch is primarily designed for timing moderately long intervals (i.e. several seconds), where the overhead imposed by the <b>tie()</b> interface does not matter. With Time::HiRes installed, it can nonetheless be used for even microsecond timing, provided that appropriate care is taken.</p>
<ul> <li>Explicitly initialize the timer by assignment. The first measurement taken before resetting the timer will be a few microseconds longer due to the overhead of the <b>tie()</b> call.</li> <li><b>Always</b> subtract the overhead of the timing code. This is true in general even if you're not using Time::Stopwatch. (High-level benchmarking tools like Benchmark.pm do this automatically.) See the code example below.</li> <li>Take as many measurements as you can to minimize random errors. The Statistics::Descriptive module may be useful for analyzing the data. This advice is also true for all benchmarking.</li> <li>Remember that a benchmark measures the time take to run the benchmark. Any generalizations to real applications may or may not be valid. If you want real world data, profile the real code in real use.</li>
</ul>
<p>The following sample code should give a relatively reasonable measurement of a the time taken by a short operation:</p>

<pre>    use Time::HiRes;  # high resolution timing required
    use Time::Stopwatch;
    use Statistics::Descriptive;
    my $stat = Statistics::Descriptive::Sparse-&gt;new();
    tie my $time, 'Time::Stopwatch';  # code timer
    tie my $wait, 'Time::Stopwatch';  # loop timer
    while ($wait &lt; 60) {  # run for one minute
        my $diff = 0;
        $time = 0; do_whatever(); $diff += $time;
        $time = 0;                $diff -= $time;
        $stat-&gt;add_data($diff);
    }
    print(&quot;count: &quot;, $stat-&gt;count(), &quot; iterations\n&quot;,
          &quot;mean:  &quot;, $stat-&gt;mean(), &quot; seconds\n&quot;,
          &quot;s.d.:  &quot;, $stat-&gt;standard_deviation(), &quot; seconds\n&quot;);
</pre>
<p>Note that the above code includes the time of the subroutine call in the measurement.</p> <h2>BUGS</h2>
<p>Since tied scalars do not (yet?) support atomic modification, use of operators like &quot;$t++&quot; or &quot;$t *= 2&quot; on timers will cause them to lose the time it takes to fetch, modify and store the value. I <i>might</i> be able to get around this by overloading the return value of &quot;FETCH&quot;, but I doubt if it's worth the trouble. Just don't do that.</p>
<p>There is no way to force low-resolution timing if Time::HiRes has been installed. I'm not sure why anyone would want to, since <b>int()</b> will do just fine if you want whole seconds, but still..</p> <h2>CHANGE LOG</h2>
<dl> 
<dt>1.00 (15 Mar 2001)</dt> 
<dd>Explicitly localized $SIG{__DIE__} when testing for Time::HiRes availability. Added &quot;A note on timing short intervals&quot; to the POD documentation. Bumped version to 1, no longer beta.</dd> 
<dt>0.03 (27 Feb 2001)</dt> 
<dd>Modified tests to give more information, reduced subsecond accuracy test to 1/10 seconds to allow for inaccurate <b>select()</b> implementations. Tweaked synopsis and README.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Time::HiRes, &quot;tie&quot; in perlfunc</p>
<p>For a higher-level approach to timing, try (among others) the modules Time::SoFar, Devel::Timer, or Benchmark. Also see the profiling modules Devel::DProf, Devel::SmallProf and Devel::OpProf.</p> <h2>AUTHORS</h2>
<p>Copyright 2000-2001, Ilmari Karonen. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Address bug reports and comments to: perl@itz.pp.sci.fi</p>
