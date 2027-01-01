---
title: "POE::Resource::Clock(3)"
name: "poe-resource-clock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resource-clock/"
description: "POE::Resource::Clock – internal clock used for ordering the queue"
---

<p>POE::Resource::Clock – internal clock used for ordering the queue</p> <h2>SYNOPSIS</h2>
<pre><code>    sub POE::Kernel::USE_POSIXRT { 0 }
    use POE;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Resource::Clock is a helper module for POE::Kernel. It provides the features to keep an internal monotonic clock and a wall clock. It also converts between this monotonic clock and the wall clock.</p>
<p>The monotonic clock is used to keep an ordered queue of events. The wall clock is used to communicate the time with user code (&quot;alarm_set&quot; in POE::Kernel, &quot;alarm_remove&quot; in POE::Kernel).</p>
<p>There are 3 possible clock sources in order of preference: POSIX::RT::Clock, Time::HiRes and &quot;time&quot; in perlfunc. Only &quot;POSIX::RT::Clock&quot; has a separate monotonic and wall clock; the other two use the same source for both clocks.</p>
<p>Clock selection and behaviour is controlled with the following:</p> <h3>USE_POSIXRT</h3>
<pre>    export POE_USE_POSIXRT=0
        or
    sub POE::Kernel::USE_POSIXRT { 0 }
</pre>
<p>Uses the &quot;monotonic&quot; clock source for queue priority and the &quot;realtime&quot; clock source for wall clock. Not used if POSIX::RT::Clock is not installed or your system does not have a &quot;monotonic&quot; clock.</p>
<p>Defaults to true. If you want the old POE behaviour, set this to 0.</p> <h3>USE_STATIC_EPOCH</h3>
<pre>    export POE_USE_STATIC_EPOCH=0
        or
    sub POE::Kernel::USE_STATIC_EPOCH { 0 }
</pre>
<p>The epoch of the POSIX::RT::Clock monotonic is different from that of the realtime clock. For instance on Linux 2.6.18, the monotonic clock is the number of seconds since system boot. This epoch is used to convert from walltime into monotonic time for &quot;alarm&quot; in POE::Kernel, &quot;alarm_add&quot; in POE::Kernel and &quot;alarm_set&quot; in POE::Kernel. If &quot;USE_STATIC_EPOCH&quot; is true (the default), then the epoch is calculated at load time. If false, the epoch is calculated each time it is needed.</p>
<p>Defaults to true. Only relevant for if using POSIX::RT::Clock. Long-running POE servers should have this set to false so that system clock skew does mess up the queue.</p>
<p>It is important to point out that without a static epoch, the ordering of the following two alarms is undefined.</p>

<pre>    $poe_kernel-&gt;alarm_set( a1 =&gt; $time );
    $poe_kernel-&gt;alarm_set( a2 =&gt; $time );
</pre> <h3>USE_EXACT_EPOCH</h3>
<pre>    export POE_USE_EXACT_EPOCH=1
        or
    sub POE::Kernel::USE_EXACT_EPOCH { 1 }
</pre>
<p>There currently no way to exactly get the monotonic clock's epoch. Instead the difference between the current monotonic clock value to the realtime clock's value is used. This is obviously inexact because there is a slight delay between the 2 system calls. Setting USE_EXACT_EPOCH to true will calculate an average of this difference over 250 ms or at least 20 samples. What's more, the system calls are done in both orders (monotonic then realtime, realtime then monotonic) to try and get a more exact value.</p>
<p>Defaults to false. Only relevant if &quot;USE_STATIC_EPOCH&quot; is true.</p> <h3>USE_HIRES</h3>
<pre>    export POE_USE_HIRES=0
        or
    sub POE::Kernel::USE_HIRES { 0 }
</pre>
<p>Use Time::HiRes as both monotonic and wall clock source. This was POE's previous default clock.</p>
<p>Defaults to true. Only relevant if &quot;USE_POSIXRT&quot; is false. Set this to false to use &quot;time&quot; in perlfunc.</p> <h2>EXPORTS</h2>
<p>This module optionally exports a few timekeeping helper functions.</p> <h3>mono2wall</h3>
<p><b>mono2wall()</b> converts a monotonic time to an epoch wall time.</p>

<pre>  my $wall = mono2wall( $monotonic );
</pre> <h3>monotime</h3>
<p><b>monotime()</b> makes a best-effort attempt to return the time from a monotonic system clock. It may fall back to non-monotonic time if there are no monotonic clocks available.</p>

<pre>  my $monotonic = monotime();
</pre> <h3>sleep</h3>
<p><b>sleep()</b> makes a best-effort attempt to sleep a particular amount of high-resolution time using a monotonic clock. This feature will degrade gracefully to non-monotonic high-resolution clocks, then low-resolution clocks, depending on available libraries.</p>

<pre>  sleep( 3.141 );
</pre> <h3>time</h3>
<p><b>time()</b> is a backwards compatible alias for <b>walltime()</b>. Please see <b>walltime()</b>'s documentation for details.</p> <h3>wall2mono</h3>
<p><b>wall2mono()</b> makes a best-effort attempt to convert wall time to its equivalent monotonic-clock time. Its feature degrades gracefully depending on clock availability.</p>

<pre>  my $monotonic = wall2mono( $epoch );
</pre> <h3>walltime</h3>
<p><b>time()</b> makes a best-effort attempt to return non-monotonic wall time at the highest available resolution known.</p>

<pre>  my $epoch = walltime();
</pre> <h2>SEE ALSO</h2>
<p>See POE::Resource for general discussion about resources and the classes that manage them.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
