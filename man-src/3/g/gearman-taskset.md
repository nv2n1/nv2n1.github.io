---
title: "Gearman::Taskset(3)"
name: "gearman-taskset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-taskset/"
description: "Gearman::Taskset – a taskset in Gearman, from the point of view of a Gearman::Client"
---

<p>Gearman::Taskset – a taskset in Gearman, from the point of view of a Gearman::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Gearman::Client;
    my $client = Gearman::Client-&gt;new;
    # waiting on a set of tasks in parallel
    my $ts = $client-&gt;new_task_set;
    $ts-&gt;add_task( "add" =&gt; "1+2", {...});
    $ts-&gt;wait();</code></pre><h2>DESCRIPTION</h2>
<p>Gearman::Taskset is a Gearman::Client's representation of tasks queue</p> <h2>METHODS</h2> <h3>new($client)</h3> <h3>wait(%opts)</h3>
<p>Waits for a response from the job server for any of the tasks listed in the taskset. Will call the <i>on_*</i> handlers for each of the tasks that have been completed, updated, etc. Doesn't return until everything has finished running or failing.</p> <h3>add_task(Gearman::Task)</h3> <h3>add_task($func, &lt;$scalar | $scalarref&gt;, &lt;$uniq | $opts_hr&gt;</h3>
<p>Adds a task to the taskset. Three different calling conventions are available.</p>
<p>$opts_hr see Gearman::Task</p>
