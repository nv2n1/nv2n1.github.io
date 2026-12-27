---
title: "TAP::Parser::Scheduler::Job(3)"
name: "tap-parser-scheduler-job"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-scheduler-job/"
description: "TAP::Parser::Scheduler::Job – A single testing job."
---

<p>TAP::Parser::Scheduler::Job – A single testing job.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::Scheduler::Job;</code></pre><h2>DESCRIPTION</h2>
<p>Represents a single test 'job'.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>    my $job = TAP::Parser::Scheduler::Job-&gt;new(
        $filename, $description
    );
</pre>
<p>Given the filename and description of a test as scalars, returns a new TAP::Parser::Scheduler::Job object.</p> <h3>Instance Methods</h3>
<p><i>&quot;on_finish&quot;</i><i></i></p>

<pre>    $self-&gt;on_finish(\&amp;method).
</pre>
<p>Register a closure to be called when this job is destroyed. The callback will be passed the &quot;TAP::Parser::Scheduler::Job&quot; object as it's only argument.</p>
<p><i>&quot;finish&quot;</i><i></i></p>

<pre>   $self-&gt;finish;
</pre>
<p>Called when a job is complete to unlock it. If a callback has been registered with &quot;on_finish&quot;, it calls it. Otherwise, it does nothing.</p> <h3>Attributes</h3>
<pre>  $self-&gt;filename;
  $self-&gt;description;
  $self-&gt;context;
</pre>
<p>These are all &quot;getters&quot; which return the data set for these attributes during object construction.</p>
<p><i>&quot;filename&quot;</i><i></i></p>
<p><i>&quot;description&quot;</i><i></i></p>
<p><i>&quot;context&quot;</i><i></i></p>
<p><i>&quot;as_array_ref&quot;</i><i></i></p>
<p>For backwards compatibility in callbacks.</p>
<p><i>&quot;is_spinner&quot;</i><i></i></p>

<pre>  $self-&gt;is_spinner;
</pre>
<p>Returns false indicating that this is a real job rather than a 'spinner'. Spinners are returned when the scheduler still has pending jobs but can't (because of locking) return one right now.</p>
