---
title: "TAP::Parser::Scheduler::Spinner(3)"
name: "tap-parser-scheduler-spinner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-scheduler-spinner/"
description: "TAP::Parser::Scheduler::Spinner – A no-op job."
---

<p>TAP::Parser::Scheduler::Spinner – A no-op job.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::Scheduler::Spinner;</code></pre><h2>DESCRIPTION</h2>
<p>A no-op job. Returned by &quot;TAP::Parser::Scheduler&quot; as an instruction to the harness to spin (keep executing tests) while the scheduler can't return a real job.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>    my $job = TAP::Parser::Scheduler::Spinner-&gt;new;
</pre>
<p>Ignores any arguments and returns a new &quot;TAP::Parser::Scheduler::Spinner&quot; object.</p> <h3>Instance Methods</h3>
<p><i>&quot;is_spinner&quot;</i><i></i></p>
<p>Returns true indicating that is a 'spinner' job. Spinners are returned when the scheduler still has pending jobs but can't (because of locking) return one right now.</p> <h2>SEE ALSO</h2>
<p>TAP::Parser::Scheduler, TAP::Parser::Scheduler::Job</p>
