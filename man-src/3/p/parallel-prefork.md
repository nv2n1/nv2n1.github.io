---
title: "Parallel::Prefork(3)"
name: "parallel-prefork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parallel-prefork/"
description: "Parallel::Prefork – A simple prefork server framework"
---

<p>Parallel::Prefork – A simple prefork server framework</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parallel::Prefork;
  
  my $pm = Parallel::Prefork-&gt;new({
    max_workers  =&gt; 10,
    trap_signals =&gt; {
      TERM =&gt; 'TERM',
      HUP  =&gt; 'TERM',
      USR1 =&gt; undef,
    }
  });
  
  while ($pm-&gt;signal_received ne 'TERM') {
    load_config();
    $pm-&gt;start(sub {
        ... do some work within the child process ...
    });
  }
  
  $pm-&gt;wait_all_children();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Parallel::Prefork&quot; is much like &quot;Parallel::ForkManager&quot;, but supports graceful shutdown and run-time reconfiguration.</p> <h2>METHODS</h2> <h3>new</h3>
<p>instantiation. Takes a hashref as an argument. Recognized attributes are as follows.</p>
<p><i>max_workers</i></p>
<p>number of worker processes (default: 10)</p>
<p><i>spawn_interval</i></p>
<p>interval in seconds between spawning child processes unless a child process exits abnormally (default: 0)</p>
<p><i>err_respawn_interval</i></p>
<p>number of seconds to deter spawning of child processes after a worker exits abnormally (default: 1)</p>
<p><i>trap_signals</i></p>
<p>hashref of signals to be trapped. Manager process will trap the signals listed in the keys of the hash, and send the signal specified in the associated value (if any) to all worker processes. If the associated value is a scalar then it is treated as the name of the signal to be sent immediately to all the worker processes. If the value is an arrayref the first value is treated the name of the signal and the second value is treated as the interval (in seconds) between sending the signal to each worker process.</p>
<p><i>on_child_reap</i></p>
<p>coderef that is called when a child is reaped. Receives the instance to the current Parallel::Prefork, the child's pid, and its exit status.</p>
<p><i>before_fork</i></p>
<p><i>after_fork</i></p>
<p>coderefs that are called in the manager process before and after fork, if being set</p> <h3>start</h3>
<p>The main routine. There are two ways to use the function.</p>
<p>If given a subref as an argument, forks child processes and executes that subref within the child processes. The processes will exit with 0 status when the subref returns.</p>
<p>The other way is to not give any arguments to the function. The function returns undef in child processes. Caller should execute the application logic and then call &quot;finish&quot; to terminate the process.</p>
<p>The &quot;start&quot; function returns true within manager process upon receiving a signal specified in the &quot;trap_signals&quot; hashref.</p> <h3>finish</h3>
<p>Child processes (when executed by a zero-argument call to &quot;start&quot;) should call this function for termination. Takes exit code as an optional argument. Only usable from child processes.</p> <h3>signal_all_children</h3>
<p>Sends signal to all worker processes. Only usable from manager process.</p> <h3><b>wait_all_children()</b></h3> <h3>wait_all_children($timeout)</h3>
<p>Waits until all worker processes exit or timeout (given as an optional argument in seconds) exceeds. The method returns the number of the worker processes still running.</p> <h2>AUTHOR</h2>
<p>Kazuho Oku</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
