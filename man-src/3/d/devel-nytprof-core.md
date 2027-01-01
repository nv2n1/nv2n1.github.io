---
title: "Devel::NYTProf::Core(3)"
name: "devel-nytprof-core"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-nytprof-core/"
description: "Devel::NYTProf::Core – load internals of Devel::NYTProf"
---

<p>Devel::NYTProf::Core – load internals of Devel::NYTProf</p> <h2>DESCRIPTION</h2>
<p>This module is not meant to be used directly. See Devel::NYTProf, Devel::NYTProf::Data, and Devel::NYTProf::Reader.</p>
<p>While it's not meant to be used directly, it is a handy place to document some internals.</p> <h2>SUBROUTINE PROFILER</h2>
<p>The subroutine profiler intercepts the &quot;entersub&quot; opcode which perl uses to invoke a subroutine, both XS subs (henceforth xsubs) and pure perl subs.</p>
<p>The following sections outline the way the subroutine profiler works:</p> <h3>Before the subroutine call</h3>
<p>The profiler records the current time, the current value of cumulative_subr_secs (as initial_subr_secs), and the current cumulative_overhead_ticks (as initial_overhead_ticks).</p>
<p>The statement profiler measures time at the start and end of processing for each statement (so time spent in the profiler, writing to the file for example, is excluded.) It accumulates the measured overhead into the cumulative_overhead_ticks variable.</p>
<p>In a similar way, the subroutine profiler measures the <i>exclusive</i> time spent in subroutines and accumulates it into the cumulative_subr_secs global.</p> <h3>Make the subroutine call</h3>
<p>The call is made by executing the original perl internal code for the &quot;entersub&quot; opcode.</p>
<p><i>Calling a perl subroutine</i></p>
<p>If the sub being called is a perl sub then when the entersub opcode returns, back into the subroutine profiler, the subroutine has been 'entered' but the first opcode of the subroutine hasn't been executed yet. Crucially though, a new scope has been entered by the entersub opcode.</p>
<p>The subroutine profiler then pushes a destructor onto the context stack. The destructor is effectively just <i>inside</i> the sub, like a &quot;local&quot;, and so will be triggered when the subroutine exits by <i>any</i> means. Also, because it was the first thing push onto the context stack, it will be triggered <i>after</i> any activity caused by the subroutines scope exiting.</p>
<p>When the destructor is invoked it calls a function which completes the measurement of the time spent in the sub (see below).</p>
<p>In this way the profiling of perl subroutines is very accurate and robust.</p>
<p><i>Calling an xsub</i></p>
<p>If the sub being called is an xsub, then control doesn't return from the entersub opcode until the xsub has returned. The profiler detects this and calls the function which completes the measurement of the time spent in the xsub.</p>
<p>So far so good, but there's a problem. What if the xsub doesn't return normally but throws an exception instead?</p>
<p>In that case (currently) the profiler acts as if the xsub was never called. Time spent inside the xsub will be allocated to the calling sub.</p> <h3>Completing the measurement</h3>
<p>The function which completes the timing of a subroutine call does the following:</p>
<p>It calculates the time spent in the statement profiler:</p>

<pre>    overhead_ticks  = cumulative_overhead_ticks - initial_overhead_ticks
</pre>
<p>and subtracts that from the total time spent 'inside' the subroutine:</p>

<pre>    incl_subr_sec = (time now - time call was made) - overhead_ticks
</pre>
<p>That gives us an accurate <i>inclusive</i> time. To get the <i>exclusive</i> time it calculates the time spent in subroutines called from the subroutine call we're measuring:</p>

<pre>    called_sub_secs = cumulative_subr_secs - initial_subr_secs
</pre>
<p>and subtracts that from the incl_subr_sec:</p>

<pre>    excl_subr_sec = incl_subr_sec - called_sub_secs
</pre>
<p>To make that easier to follow, consider a call to a sub that calls no others. In that case cumulative_subr_secs remains unchanged during the call, so called_sub_secs is zero, and excl_subr_sec is the same as incl_subr_sec.</p>
<p>Finally, it adds the exclusive time to the cumulative exclusive time:</p>

<pre>    cumulative_subr_secs += excl_subr_sec
</pre> <h2>AUTHOR</h2>
<p><b>Tim Bunce</b>, &lt;http://blog.timbunce.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2008, 2009 by Tim Bunce.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
