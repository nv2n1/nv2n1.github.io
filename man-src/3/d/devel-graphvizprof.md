---
title: "Devel::GraphVizProf(3)"
name: "devel-graphvizprof"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-graphvizprof/"
description: "Devel::GraphVizProf – per-line Perl profiler (with graph output)"
---

<p>Devel::GraphVizProf – per-line Perl profiler (with graph output)</p> <h2>SYNOPSIS</h2>
<pre><code>        perl -d:GraphVizProf test.pl &gt; test.dot
        dot -Tpng test.dot &gt; test.png</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: This module is a hack of Devel::SmallProf by Ted Ashton. It has been modified by Leon Brocard to produce output for GraphViz, but otherwise the only thing I have done is change the name. I hope to get my patches put into the main Devel::SmallProf code eventually, or alternatively read the output of Devel::SmallProf. Anyway, the normal documentation, which you can probably ignore, follows.</p>
<p>The Devel::GraphVizProf profiler is focused on the time taken for a program run on a line-by-line basis. It is intended to be as &quot;small&quot; in terms of impact on the speed and memory usage of the profiled program as possible and also in terms of being simple to use. Those statistics are placed in the file <i>smallprof.out</i> in the following format:</p>

<pre>        &lt;num&gt; &lt;time&gt; &lt;ctime&gt; &lt;line&gt;:&lt;text&gt;
</pre>
<p>where &lt;num&gt; is the number of times that the line was executed, &lt;time&gt; is the amount of &quot;wall time&quot; (time according the the clock on the wall vs. cpu time) spent executing it, &lt;ctime&gt; is the amount of cpu time expended on it and &lt;line&gt; and &lt;text&gt; are the line number and the actual text of the executed line (read from the file).</p>
<p>The package uses the debugging hooks in Perl and thus needs the <b>-d</b> switch, so to profile <i>test.pl</i>, use the command:</p>

<pre>        perl5 -d:GraphVizProf test.pl
</pre>
<p>Once the script is done, the statistics in <i>smallprof.out</i> can be sorted to show which lines took the most time. The output can be sorted to find which lines take the longest, either with the sort command:</p>

<pre>        sort -k 2nr,2 smallprof.out | less
</pre>
<p>or a perl script:</p>

<pre>        open(PROF,&quot;smallprof.out&quot;);
        @sorted = sort {(split(/\s+/,$b))[2] &lt;=&gt;
                        (split(/\s+/,$a))[2]} &lt;PROF&gt;;
        close PROF;
        print join('',@sorted);
</pre> <h2>NOTES</h2>
<ul> <li>The &quot;wall time&quot; readings come from Time::HiRes and are reasonably useful, at least on my system. The cpu times come from the 'times' built-in and the granularity is not necessarily as small as with the wall time. On some systems this column may be useful. On others it may not.</li> <li>GraphVizProf does attempt to make up for its shortcomings by subtracting a small amount from each timing (null time compensation). This should help somewhat with the accuracy.</li> <li>GraphVizProf depends on the Time::HiRes package to do its timings. It claims to require version 1.20, but may work with earlier versions, depending on your platform.</li>
</ul> <h2>OPTIONS</h2>
<p>GraphVizProf has 3 variables which can be used during your script to affect what gets profiled.</p>
<ul> <li>If you do not wish to see lines which were never called, set the variable &quot;$DB::drop_zeros = 1&quot;. With &quot;drop_zeros&quot; set, GraphVizProf can be used for basic coverage analysis.</li> <li>To turn off profiling for a time, insert a &quot;$DB::profile = 0&quot; into your code (profiling may be turned back on with &quot;$DB::profile = 1&quot;). All of the time between profiling being turned off and back on again will be lumped together and reported on the &quot;$DB::profile = 0&quot; line. This can be used to summarize a subroutine call or a chunk of code.</li> <li>To only profile code in a certain package, set the %DB::packages array. For example, to see only the code in packages &quot;main&quot; and &quot;Test1&quot;, do this:  <pre>        %DB::packages = ( 'main' =&gt; 1, 'Test1' =&gt; 1 );
    </pre> </li> <li>These variables can be put in a file called <i>.smallprof</i> in the current directory. For example, a <i>.smallprof</i> containing  <pre>        $DB::drop_zeros = 1;
        $DB::profile = 0;
    </pre> <p>will set GraphVizProf to not report lines which are never touched for any file profiled in that directory and will set profiling off initially (presumably to be turned on only for a small portion of code).</p> </li>
</ul> <h2>INSTALLATION</h2>
<p>Just the usual</p>

<pre>        perl Makefile.PL
        make
        make test
        make install
</pre>
<p>and should install fine via the CPAN module.</p> <h2>BUGS</h2>
<p>Subroutine calls are currently not under the control of %DB::packages. This should not be a great inconvenience in general.</p>
<p>The handling of evals is bad news. This is due to Perl's handling of evals under the <b>-d</b> flag. For certain evals, <b>caller()</b> returns '(eval n)' for the filename and for others it doesn't. For some of those which it does, the array &quot;@{'_&lt;filename'}&quot; contains the code of the eval. For others it doesn't. Sometime, when I've an extra tuit or two, I'll figure out why and how I can compensate for this.</p>
<p>Comments, advice and questions are welcome. If you see inefficent stuff in this module and have a better way, please let me know.</p> <h2>AUTHOR</h2>
<p>Ted Ashton &lt;ashted@southern.edu&gt;</p>
<p>GraphVizProf was developed from code originally posted to usenet by Philippe Verdret &lt;philippe.verdret@sonovision-itep.fr&gt;. Special thanks to Geoffrey Broadwell &lt;habusan2@sprynet.com&gt; for his assistance on the Win32 platform and to Philippe for his patient assistance in testing and debugging.</p>
<p>Copyright (c) 1997 Ted Ashton</p>
<p>This module is free software; you can redistribute it or modify it under the Perl License, a copy of which is available at &lt;http://dev.perl.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>Devel::DProf, Time::HiRes.</p>
