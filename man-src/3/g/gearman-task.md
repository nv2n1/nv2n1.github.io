---
title: "Gearman::Task(3)"
name: "gearman-task"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-task/"
description: "Gearman::Task – a task in Gearman, from the point of view of a client"
---

<p>Gearman::Task – a task in Gearman, from the point of view of a client</p> <h2>SYNOPSIS</h2>
<pre><code>    my $task = Gearman::Task-&gt;new("add", "1+2", {
            ...
    });
    $taskset-&gt;add_task($task);
    $client-&gt;do_task($task);
    $client-&gt;dispatch_background($task);</code></pre><h2>DESCRIPTION</h2>
<p><i>Gearman::Task</i> is a Gearman::Client's representation of a task to be done.</p> <h2>USAGE</h2> <h3>Gearman::Task-&gt;new($func, $arg, \%options)</h3>
<p>Creates a new <i>Gearman::Task</i> object, and returns the object.</p>
<p><i>$func</i><i></i> is the function name to be run. (that you have a worker registered to process)</p>
<p><i>$arg</i><i></i> is an opaque scalar or scalarref representing the argument(s) to pass to the distributed function. If you want to pass multiple arguments, you must encode them somehow into this one. That's up to you and your worker.</p>
<p><i>%options</i><i></i> can contain:</p>
<ul> <li>uniq <p>A key which indicates to the server that other tasks with the same function name and key will be merged into one. That is, the task will be run just once, but all the listeners waiting on that job will get the response multiplexed back to them.</p> <p>Uniq may also contain the magic value &quot;-&quot; (a single hyphen) which means the uniq key is the contents of the args.</p> </li> <li>on_complete <p>A subroutine reference to be invoked when the task is completed. The subroutine will be passed a reference to the return value from the worker process.</p> </li> <li>on_fail <p>A subroutine reference to be invoked when the task fails (or fails for the last time, if retries were specified). The reason could be passed to this callback as an argument. This callback won't be called after a failure if more retries are still possible.</p> </li> <li>on_retry <p>A subroutine reference to be invoked when the task fails, but is about to be retried.</p> <p>Is passed one argument, what retry attempt number this is. (starts with 1)</p> </li> <li>on_status <p>A subroutine reference to be invoked if the task emits status updates. Arguments passed to the subref are ($numerator, $denominator), where those are left up to the client and job to determine.</p> </li> <li>on_warning <p>A subroutine reference to be invoked if the task emits status updates. Arguments passed to the subref are ($numerator, $denominator), where those are left up to the client and job to determine.</p> </li> <li>retry_count <p>Number of times job will be retried if there are failures. Defaults to 0.</p> </li> <li>high_priority <p><b>the option high_priority is deprecated</b>. Use &quot;priority =&gt; high&quot; instead. Boolean, whether this job should take priority over other jobs already enqueued.</p> </li> <li>priority <p>valid value:</p> </li>
</ul> <ul> <li>high</li> <li>normal (default)</li> <li>low</li>
</ul> 
<ul> <li>timeout <p>Automatically fail, calling your on_fail callback, after this many seconds have elapsed without an on_fail or on_complete being called. Defaults to 0, which means never. Bypasses any retry_count remaining.</p> </li> <li>try_timeout <p>Automatically fail, calling your on_retry callback (or on_fail if out of retries), after this many seconds have elapsed. Defaults to 0, which means never.</p> </li>
</ul>
