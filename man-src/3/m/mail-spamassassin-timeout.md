---
title: "Mail::SpamAssassin::Timeout(3)"
name: "mail-spamassassin-timeout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-timeout/"
description: "Mail::SpamAssassin::Timeout – safe, reliable timeouts in perl"
---

<p>Mail::SpamAssassin::Timeout – safe, reliable timeouts in perl</p> <h2>SYNOPSIS</h2>
<pre><code>    # non-timeout code...
    my $t = Mail::SpamAssassin::Timeout-&gt;new({ secs =&gt; 5, deadline =&gt; $when });
    $t-&gt;run(sub {
        # code to run with a 5-second timeout...
    });
    if ($t-&gt;timed_out()) {
        # do something...
    }
    # more non-timeout code...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a safe, reliable and clean API to provide <a href="/docs/linux/man/2-alarm/">alarm</a>(2)-based timeouts for perl code.</p>
<p>Note that $SIG{ALRM} is used to provide the timeout, so this will not interrupt out-of-control regular expression matches.</p>
<p>Nested timeouts are supported.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>my $t = Mail::SpamAssassin::Timeout-&gt;new({ ... options ... });</dt> 
<dd>Constructor. Options include:</dd>
</dl> <dl> 
<dt>secs =&gt; $seconds</dt> 
<dd>time interval, in seconds. Optional; if neither &quot;secs&quot; nor &quot;deadline&quot; is specified, no timeouts will be applied.</dd> 
<dt>deadline =&gt; $unix_timestamp</dt> 
<dd>Unix timestamp (seconds since epoch) when a timeout is reached in the latest. Optional; if neither <b>secs</b> nor <b>deadline</b> is specified, no timeouts will be applied. If both are specified, the shorter interval of the two prevails.</dd>
</dl> 
<dl> 
<dt>$t-&gt;run($coderef)</dt> 
<dd>Run a code reference within the currently-defined timeout. <p>The timeout is as defined by the <b>secs</b> and <b>deadline</b> parameters to the constructor.</p> <p>Returns whatever the subroutine returns, or &quot;undef&quot; on timeout. If the timer times out, &quot;$t-&gt;timed_out()&quot; will return 1.</p> <p>Time elapsed is not cumulative; multiple runs of &quot;run&quot; will restart the timeout from scratch. On the other hand, nested timers do observe outer timeouts if they are shorter, resignalling a timeout to the level which established them, i.e. code running under an inner timer can not exceed the time limit established by an outer timer. When restarting an outer timer on return, elapsed time of a running code is taken into account.</p> </dd> 
<dt>$t-&gt;run_and_catch($coderef)</dt> 
<dd>Run a code reference, as per &quot;$t-&gt;run()&quot;, but also catching any die() calls within the code reference. <p>Returns &quot;undef&quot; if no die() call was executed and $@ was unset, or the value of $@ if it was set. (The timeout event doesn't count as a die().)</p> </dd> 
<dt>$t-&gt;<b>timed_out()</b></dt> 
<dd>Returns 1 if the most recent code executed in run() timed out, or &quot;undef&quot; if it did not.</dd> 
<dt>$t-&gt;<b>reset()</b></dt> 
<dd>If called within a run() code reference, causes the current alarm timer to be restored to its original setting (useful after our alarm setting was clobbered by some underlying module).</dd>
</dl>
