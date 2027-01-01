---
title: "Devel::DProf(3)"
name: "devel-dprof"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-dprof/"
description: "Devel::DProf – a DEPRECATED Perl code profiler"
---

<p>Devel::DProf – a DEPRECATED Perl code profiler</p> <h2>SYNOPSIS</h2>
<pre><code>        perl -d:DProf test.pl</code></pre><h2>ACHTUNG!</h2>
<p>&quot;Devel::DProf&quot; is <b>DEPRECATED</b> and will be removed from a future version of Perl. We strongly recommend that you install and use Devel::NYTProf instead, as it offers significantly improved profiling and reporting.</p> <h2>DESCRIPTION</h2>
<p>The Devel::DProf package is a Perl code profiler. This will collect information on the execution time of a Perl script and of the subs in that script. This information can be used to determine which subroutines are using the most time and which subroutines are being called most often. This information can also be used to create an execution graph of the script, showing subroutine relationships.</p>
<p>To profile a Perl script run the perl interpreter with the <b>-d</b> debugging switch. The profiler uses the debugging hooks. So to profile script <i>test.pl</i> the following command should be used:</p>

<pre>        perl -d:DProf test.pl
</pre>
<p>When the script terminates (or when the output buffer is filled) the profiler will dump the profile information to a file called <i>tmon.out</i>. A tool like <i>dprofpp</i> can be used to interpret the information which is in that profile. The following command will print the top 15 subroutines which used the most time:</p>

<pre>        dprofpp
</pre>
<p>To print an execution graph of the subroutines in the script use the following command:</p>

<pre>        dprofpp -T
</pre>
<p>Consult dprofpp for other options.</p> <h2>PROFILE FORMAT</h2>
<p>The old profile is a text file which looks like this:</p>

<pre>        #fOrTyTwO
        $hz=100;
        $XS_VERSION='DProf 19970606';
        # All values are given in HZ
        $rrun_utime=2; $rrun_stime=0; $rrun_rtime=7
        PART2
        + 26 28 566822884 DynaLoader::import
        - 26 28 566822884 DynaLoader::import
        + 27 28 566822885 main::bar
        - 27 28 566822886 main::bar
        + 27 28 566822886 main::baz
        + 27 28 566822887 main::bar
        - 27 28 566822888 main::bar
        [....]
</pre>
<p>The first line is the magic number. The second line is the hertz value, or clock ticks, of the machine where the profile was collected. The third line is the name and version identifier of the tool which created the profile. The fourth line is a comment. The fifth line contains three variables holding the user time, system time, and realtime of the process while it was being profiled. The sixth line indicates the beginning of the sub entry/exit profile section.</p>
<p>The columns in <b>PART2</b> are:</p>

<pre>        sub entry(+)/exit(-) mark
        app's user time at sub entry/exit mark, in ticks
        app's system time at sub entry/exit mark, in ticks
        app's realtime at sub entry/exit mark, in ticks
        fully-qualified sub name, when possible
</pre>
<p>With newer perls another format is used, which may look like this:</p>

<pre>        #fOrTyTwO
        $hz=10000;
        $XS_VERSION='DProf 19971213';
        # All values are given in HZ
        $over_utime=5917; $over_stime=0; $over_rtime=5917;
        $over_tests=10000;
        $rrun_utime=1284; $rrun_stime=0; $rrun_rtime=1284;
        $total_marks=6;
        PART2
        @ 406 0 406
        &amp; 2 main bar
        + 2
        @ 456 0 456
        - 2
        @ 1 0 1
        &amp; 3 main baz
        + 3
        @ 141 0 141
        + 2
        @ 141 0 141
        - 2
        @ 1 0 1
        &amp; 4 main foo
        + 4
        @ 142 0 142
        + &amp; Devel::DProf::write
        @ 5 0 5
        - &amp; Devel::DProf::write
</pre>
<p>(with high value of $ENV{PERL_DPROF_TICKS}).</p>
<p>New &quot;$over_*&quot; values show the measured overhead of making $over_tests calls to the profiler These values are used by the profiler to subtract the overhead from the runtimes.</p>
<p>Lines starting with &quot;@&quot; mark the amount of time passed since the previous &quot;@&quot; line. The numbers following the &quot;@&quot; are integer tick counts representing user, system, and real time. Divide these numbers by the $hz value in the header to get seconds.</p>
<p>Lines starting with &quot;&amp;&quot; map subroutine identifiers (an integer) to subroutine packages and names. These should only occur once per subroutine.</p>
<p>Lines starting with &quot;+&quot; or &quot;-&quot; mark normal entering and exit of subroutines. The number following is a reference to a subroutine identifier.</p>
<p>Lines starting with &quot;*&quot; mark where subroutines are entered by goto &amp;subr, but note that the return will still be marked as coming from the original sub. The sequence might look like this:</p>

<pre>        + 5
        * 6
        - 5
</pre>
<p>Lines starting with &quot;/&quot; is like &quot;-&quot; but mark where subroutines are exited by dying. Example:</p>

<pre>        + 5
        + 6
        / 6
        / 5
</pre>
<p>Finally you might find &quot;@&quot; time stamp marks surrounded by &quot;+ &amp; Devel::DProf::write&quot; and &quot;- &amp; Devel::DProf::write&quot; lines. These 3 lines are outputted when printing of the mark above actually consumed measurable time.</p> <h2>AUTOLOAD</h2>
<p>When Devel::DProf finds a call to an &amp;AUTOLOAD subroutine it looks at the $AUTOLOAD variable to find the real name of the sub being called. See &quot;Autoloading&quot; in perlsub.</p> <h2>ENVIRONMENT</h2>
<p>&quot;PERL_DPROF_BUFFER&quot; sets size of output buffer in words. Defaults to 2**14.</p>
<p>&quot;PERL_DPROF_TICKS&quot; sets number of ticks per second on some systems where a replacement for <b>times()</b> is used. Defaults to the value of &quot;HZ&quot; macro.</p>
<p>&quot;PERL_DPROF_OUT_FILE_NAME&quot; sets the name of the output file. If not set, defaults to tmon.out.</p> <h2>BUGS</h2>
<p>Builtin functions cannot be measured by Devel::DProf.</p>
<p>With a newer Perl DProf relies on the fact that the numeric slot of $DB::sub contains an address of a subroutine. Excessive manipulation of this variable may overwrite this slot, as in</p>

<pre>  $DB::sub = 'current_sub';
  ...
  $addr = $DB::sub + 0;
</pre>
<p>will set this numeric slot to numeric value of the string &quot;current_sub&quot;, i.e., to 0. This will cause a segfault on the exit from this subroutine. Note that the first assignment above does not change the numeric slot (it will <i>mark</i> it as invalid, but will not write over it).</p>
<p>Another problem is that if a subroutine exits using goto(LABEL), last(LABEL) or next(LABEL) then perl may crash or Devel::DProf will die with the error:</p>

<pre>   panic: Devel::DProf inconsistent subroutine return
</pre>
<p>For example, this code will break under Devel::DProf:</p>

<pre>   sub foo {
     last FOO;
   }
   FOO: {
     foo();
   }
</pre>
<p>A pattern like this is used by Test::More's <b>skip()</b> function, for example. See perldiag for more details.</p> <h2>SEE ALSO</h2>
<p>perl, dprofpp, <b><a href="/docs/linux/man/2-times/">times</a></b>(2)</p>
