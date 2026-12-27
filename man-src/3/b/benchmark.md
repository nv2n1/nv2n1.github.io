---
title: "Benchmark(3)"
name: "benchmark"
section: "3"
letter: "b"
url: "/docs/linux/man/3-benchmark/"
description: "Benchmark – Benchmark running times of Perl code"
---

<p>Benchmark – Benchmark running times of Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>    use Benchmark qw(:all);
    timethis($count, "code");
    # Use Perl code in strings...
    timethese($count, {
        'Name1' =&gt; '...code1...',
        'Name2' =&gt; '...code2...',
    });
    # ... or use subroutine references.
    timethese($count, {
        'Name1' =&gt; sub { ...code1... },
        'Name2' =&gt; sub { ...code2... },
    });
    # cmpthese can be used both ways as well
    cmpthese($count, {
        'Name1' =&gt; '...code1...',
        'Name2' =&gt; '...code2...',
    });
    cmpthese($count, {
        'Name1' =&gt; sub { ...code1... },
        'Name2' =&gt; sub { ...code2... },
    });
    # ...or in two stages
    $results = timethese($count,
        {
            'Name1' =&gt; sub { ...code1... },
            'Name2' =&gt; sub { ...code2... },
        },
        'none'
    );
    cmpthese( $results );
    my $t1 = timeit($count, '...other code...');
    print "$count loops of other code took:", timestr($t1),"\n";
    my $t2 = countit($time, '...other code...');
    $count = $t2-&gt;iters;
    print "$count loops of other code took:", timestr($t2),"\n";
    # Enable hires wallclock timing if possible
    use Benchmark ':hireswallclock';</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Benchmark&quot; module encapsulates a number of routines to help you figure out how long it takes to execute some code.</p>
<p>&quot;timethis&quot; - Run a chunk of code several times</p>
<p>&quot;timethese&quot; - Run several chunks of code several times</p>
<p>&quot;cmpthese&quot; - Print results of &quot;timethese&quot; as a comparison chart</p>
<p>&quot;timeit&quot; - Run a chunk of code and see how long it goes</p>
<p>&quot;countit&quot; - See how many times a chunk of code runs in a given time</p> <h3>Methods</h3>
<dl> 
<dt>new</dt> 
<dd>Returns the current time. Example:  <pre>    use Benchmark;
    my $t0 = Benchmark-&gt;new;
    # ... your code here ...
    my $t1 = Benchmark-&gt;new;
    my $td = timediff($t1, $t0);
    print &quot;the code took:&quot;,timestr($td),&quot;\n&quot;;
    </pre> </dd> 
<dt>debug</dt> 
<dd>Enables or disable debugging by setting the $Benchmark::Debug flag:  <pre>    Benchmark-&gt;debug(1);
    my $t = timeit(10, ' 5 ** $Global ');
    Benchmark-&gt;debug(0);
    </pre> </dd> 
<dt>iters</dt> 
<dd>Returns the number of iterations.</dd>
</dl> <h3>Standard Exports</h3>
<p>The following routines will be exported into your namespace if you use the Benchmark module:</p>
<dl> 
<dt>timeit(COUNT, CODE)</dt> 
<dd>Arguments: COUNT is the number of times to run the loop, and CODE is the code to run. CODE may be either a code reference or a string to be eval'd; either way it will be run in the caller's package. <p>Returns: a Benchmark object.</p> </dd> 
<dt>timethis ( COUNT, CODE, [ TITLE, [ STYLE ]] )</dt> 
<dd>Time COUNT iterations of CODE. CODE may be a string to eval or a code reference; either way the CODE will run in the caller's package. Results will be printed to STDOUT as TITLE followed by the times. TITLE defaults to &quot;timethis COUNT&quot; if none is provided. STYLE determines the format of the output, as described for <b>timestr()</b> below. <p>The COUNT can be zero or negative: this means the <i>minimum number of</i> <i>CPU seconds</i> to run. A zero signifies the default of 3 seconds. For example to run at least for 10 seconds:</p>  <pre>        timethis(-10, $code);
    </pre> <p>or to run two pieces of code tests for at least 3 seconds:</p>  <pre>        timethese(0, { test1 =&gt; '...', test2 =&gt; '...'});
    </pre> <p>CPU seconds is, in UNIX terms, the user time plus the system time of the process itself, as opposed to the real (wallclock) time and the time spent by the child processes. Less than 0.1 seconds is not accepted (-0.01 as the count, for example, will cause a fatal runtime exception).</p> <p>Note that the CPU seconds is the <b>minimum</b> time: CPU scheduling and other operating system factors may complicate the attempt so that a little bit more time is spent. The benchmark output will, however, also tell the number of $code runs/second, which should be a more interesting number than the actually spent seconds.</p> <p>Returns a Benchmark object.</p> </dd> 
<dt>timethese ( COUNT, CODEHASHREF, [ STYLE ] )</dt> 
<dd>The CODEHASHREF is a reference to a hash containing names as keys and either a string to eval or a code reference for each value. For each (KEY, VALUE) pair in the CODEHASHREF, this routine will call  <pre>        timethis(COUNT, VALUE, KEY, STYLE);
    </pre> <p>The routines are called in string comparison order of KEY.</p> <p>The COUNT can be zero or negative, see <b>timethis()</b>.</p> <p>Returns a hash reference of Benchmark objects, keyed by name.</p> </dd> 
<dt>timediff ( T1, T2 )</dt> 
<dd>Returns the difference between two Benchmark times as a Benchmark object suitable for passing to <b>timestr()</b>.</dd> 
<dt>timestr ( TIMEDIFF, [ STYLE, [ FORMAT ] ] )</dt> 
<dd>Returns a string that formats the times in the TIMEDIFF object in the requested STYLE. TIMEDIFF is expected to be a Benchmark object similar to that returned by <b>timediff()</b>. <p>STYLE can be any of 'all', 'none', 'noc', 'nop' or 'auto'. 'all' shows each of the 5 times available ('wallclock' time, user time, system time, user time of children, and system time of children). 'noc' shows all except the two children times. 'nop' shows only wallclock and the two children times. 'auto' (the default) will act as 'all' unless the children times are both zero, in which case it acts as 'noc'. 'none' prevents output.</p> <p>FORMAT is the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-style format specifier (without the leading '%') to use to print the times. It defaults to '5.2f'.</p> </dd>
</dl> <h3>Optional Exports</h3>
<p>The following routines will be exported into your namespace if you specifically ask that they be imported:</p>
<dl> 
<dt>clearcache ( COUNT )</dt> 
<dd>Clear the cached time for COUNT rounds of the null loop.</dd> 
<dt>clearallcache ( )</dt> 
<dd>Clear all cached times.</dd> 
<dt>cmpthese ( COUNT, CODEHASHREF, [ STYLE ] )</dt> 
 
<dt>cmpthese ( RESULTSHASHREF, [ STYLE ] )</dt> 
<dd>Optionally calls <b>timethese()</b>, then outputs comparison chart. This:  <pre>    cmpthese( -1, { a =&gt; &quot;++\$i&quot;, b =&gt; &quot;\$i *= 2&quot; } );
    </pre> <p>outputs a chart like:</p>  <pre>           Rate    b    a
    b 2831802/s   -- -61%
    a 7208959/s 155%   --
    </pre> <p>This chart is sorted from slowest to fastest, and shows the percent speed difference between each pair of tests.</p> <p>&quot;cmpthese&quot; can also be passed the data structure that <b>timethese()</b> returns:</p>  <pre>    my $results = timethese( -1,
        { a =&gt; &quot;++\$i&quot;, b =&gt; &quot;\$i *= 2&quot; } );
    cmpthese( $results );
    </pre> <p>in case you want to see both sets of results. If the first argument is an unblessed hash reference, that is RESULTSHASHREF; otherwise that is COUNT.</p> <p>Returns a reference to an ARRAY of rows, each row is an ARRAY of cells from the above chart, including labels. This:</p>  <pre>    my $rows = cmpthese( -1,
        { a =&gt; '++$i', b =&gt; '$i *= 2' }, &quot;none&quot; );
    </pre> <p>returns a data structure like:</p>  <pre>    [
        [ '',       'Rate',   'b',    'a' ],
        [ 'b', '2885232/s',  '--', '-59%' ],
        [ 'a', '7099126/s', '146%',  '--' ],
    ]
    </pre> <p><b>NOTE</b>: This result value differs from previous versions, which returned the timethese() result structure. If you want that, just use the two statement &quot;timethese&quot;...&quot;cmpthese&quot; idiom shown above.</p> <p>Incidentally, note the variance in the result values between the two examples; this is typical of benchmarking. If this were a real benchmark, you would probably want to run a lot more iterations.</p> </dd> 
<dt>countit(TIME, CODE)</dt> 
<dd>Arguments: TIME is the minimum length of time to run CODE for, and CODE is the code to run. CODE may be either a code reference or a string to be eval'd; either way it will be run in the caller's package. <p>TIME is <i>not</i> negative. <b>countit()</b> will run the loop many times to calculate the speed of CODE before running it for TIME. The actual time run for will usually be greater than TIME due to system clock resolution, so it's best to look at the number of iterations divided by the times that you are concerned with, not just the iterations.</p> <p>Returns: a Benchmark object.</p> </dd> 
<dt>disablecache ( )</dt> 
<dd>Disable caching of timings for the null loop. This will force Benchmark to recalculate these timings for each new piece of code timed.</dd> 
<dt>enablecache ( )</dt> 
<dd>Enable caching of timings for the null loop. The time taken for COUNT rounds of the null loop will be calculated only once for each different COUNT used.</dd> 
<dt>timesum ( T1, T2 )</dt> 
<dd>Returns the sum of two Benchmark times as a Benchmark object suitable for passing to <b>timestr()</b>.</dd>
</dl> <h3>:hireswallclock</h3>
<p>If the Time::HiRes module has been installed, you can specify the special tag &quot;:hireswallclock&quot; for Benchmark (if Time::HiRes is not available, the tag will be silently ignored). This tag will cause the wallclock time to be measured in microseconds, instead of integer seconds. Note though that the speed computations are still conducted in CPU time, not wallclock time.</p> <h2>Benchmark Object</h2>
<p>Many of the functions in this module return a Benchmark object, or in the case of timethese(), a reference to a hash, the values of which are Benchmark objects. This is useful if you want to store or further process results from Benchmark functions.</p>
<p>Internally the Benchmark object holds timing values, described in &quot;NOTES&quot; below. The following methods can be used to access them:</p>
<dl> 
<dt>cpu_p</dt> 
<dd>Total CPU (User + System) of the main (parent) process.</dd> 
<dt>cpu_c</dt> 
<dd>Total CPU (User + System) of any children processes.</dd> 
<dt>cpu_a</dt> 
<dd>Total CPU of parent and any children processes.</dd> 
<dt>real</dt> 
<dd>Real elapsed time &quot;wallclock seconds&quot;.</dd> 
<dt>iters</dt> 
<dd>Number of iterations run.</dd>
</dl>
<p>The following illustrates use of the Benchmark object:</p>

<pre>    my $result = timethis(100000, sub { ... });
    print &quot;total CPU = &quot;, $result-&gt;cpu_a, &quot;\n&quot;;
</pre> <h2>NOTES</h2>
<p>The data is stored as a list of values from the time and times functions:</p>

<pre>      ($real, $user, $system, $children_user, $children_system, $iters)
</pre>
<p>in seconds for the whole loop (not divided by the number of rounds).</p>
<p>The timing is done using <b><a href="/docs/linux/man/3-time/">time</a></b>(3) and <b><a href="/docs/linux/man/3-times/">times</a></b>(3).</p>
<p>Code is executed in the caller's package.</p>
<p>The time of the null loop (a loop with the same number of rounds but empty loop body) is subtracted from the time of the real loop.</p>
<p>The null loop times can be cached, the key being the number of rounds. The caching can be controlled using calls like these:</p>

<pre>    clearcache($key);
    clearallcache();
    disablecache();
    enablecache();
</pre>
<p>Caching is off by default, as it can (usually slightly) decrease accuracy and does not usually noticeably affect runtimes.</p> <h2>EXAMPLES</h2>
<p>For example,</p>

<pre>    use Benchmark qw( cmpthese ) ;
    my $x = 3;
    cmpthese( -5, {
        a =&gt; sub{$x*$x},
        b =&gt; sub{$x**2},
    } );
</pre>
<p>outputs something like this:</p>

<pre>   Benchmark: running a, b, each for at least 5 CPU seconds...
          Rate    b    a
   b 1559428/s   -- -62%
   a 4152037/s 166%   --
</pre>
<p>while</p>

<pre>    use Benchmark qw( timethese cmpthese ) ;
    my $x = 3;
    my $r = timethese( -5, {
        a =&gt; sub{$x*$x},
        b =&gt; sub{$x**2},
    } );
    cmpthese $r;
</pre>
<p>outputs something like this:</p>

<pre>    Benchmark: running a, b, each for at least 5 CPU seconds...
             a: 10 wallclock secs ( 5.14 usr +  0.13 sys =  5.27 CPU) @ 3835055.60/s (n=20210743)
             b:  5 wallclock secs ( 5.41 usr +  0.00 sys =  5.41 CPU) @ 1574944.92/s (n=8520452)
           Rate    b    a
    b 1574945/s   -- -59%
    a 3835056/s 144%   --
</pre> <h2>INHERITANCE</h2>
<p>Benchmark inherits from no other class, except of course from Exporter.</p> <h2>CAVEATS</h2>
<p>Comparing eval'd strings with code references will give you inaccurate results: a code reference will show a slightly slower execution time than the equivalent eval'd string.</p>
<p>The real time timing is done using <b><a href="/docs/linux/man/2-time/">time</a></b>(2) and the granularity is therefore only one second.</p>
<p>Short tests may produce negative figures because perl can appear to take longer to execute the empty loop than a short test; try:</p>

<pre>    timethis(100,'1');
</pre>
<p>The system time of the null loop might be slightly more than the system time of the loop with the actual code and therefore the difference might end up being &lt; 0.</p> <h2>SEE ALSO</h2>
<p>Devel::NYTProf - a Perl code profiler</p> <h2>AUTHORS</h2>
<p>Jarkko Hietaniemi &lt;<i>jhi@iki.fi</i>&gt;, Tim Bunce &lt;<i>Tim.Bunce@ig.co.uk</i>&gt;</p> <h2>MODIFICATION HISTORY</h2>
<p>September 8th, 1994; by Tim Bunce.</p>
<p>March 28th, 1997; by Hugo van der Sanden: added support for code references and the already documented 'debug' method; revamped documentation.</p>
<p>April 04-07th, 1997: by Jarkko Hietaniemi, added the run-for-some-time functionality.</p>
<p>September, 1999; by Barrie Slaymaker: math fixes and accuracy and efficiency tweaks. Added <b>cmpthese()</b>. A result is now returned from <b>timethese()</b>. Exposed <b>countit()</b> (was <b>runfor()</b>).</p>
<p>December, 2001; by Nicholas Clark: make <b>timestr()</b> recognise the style 'none' and return an empty string. If cmpthese is calling timethese, make it pass the style in. (so that 'none' will suppress output). Make sub new dump its debugging output to STDERR, to be consistent with everything else. All bugs found while writing a regression test.</p>
<p>September, 2002; by Jarkko Hietaniemi: add ':hireswallclock' special tag.</p>
<p>February, 2004; by Chia-liang Kao: make cmpthese and timestr use time statistics for children instead of parent when the style is 'nop'.</p>
<p>November, 2007; by Christophe Grosjean: make cmpthese and timestr compute time consistently with style argument, default is 'all' not 'noc' any more.</p>
