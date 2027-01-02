---
title: "Mojo::IOLoop::ReadWriteProcess::Queue(3)"
name: "mojo-ioloop-readwriteprocess-queue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-queue/"
description: "Mojo::IOLoop::ReadWriteProcess::Queue – Queue for Mojo::IOLoop::ReadWriteProcess objects."
---

<p>Mojo::IOLoop::ReadWriteProcess::Queue – Queue for Mojo::IOLoop::ReadWriteProcess objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess qw(queue process);
    my $n_proc = 20;
    my $fired;
    my $q = queue;
    $q-&gt;pool-&gt;maximum_processes(2); # Max 2 processes in parallel
    $q-&gt;queue-&gt;maximum_processes(10); # Max queue is 10
    $q-&gt;add( process sub { return 42 } ) for 1..7;
    # Subscribe to all "stop" events in the pool
    $q-&gt;once(stop =&gt; sub { $fired++; });
    # Consume the queue
    $q-&gt;consume();
    my $all = $q-&gt;done; # All processes, Mojo::Collection of Mojo::IOLoop::ReadWriteProcess
    # Set your own running pool
    $q-&gt;pool(parallel sub { return 42 } =&gt; 5);
    # Set your own queue
    $q-&gt;queue(parallel sub { return 42 } =&gt; 20);
    $q-&gt;consume();</code></pre><h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Queue inherits all methods from Mojo::Base and implements the following new ones. Note: It proxies all the other methods of Mojo::IOLoop::ReadWriteProcess for the whole process group.</p> <h3>add</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(queue process);
    my $q = queue();
    $q-&gt;add(sub { print &quot;Hello 2! &quot; });
    $q-&gt;add(process sub { print &quot;Hello 2! &quot; });
</pre>
<p>Add the process to the queue.</p> <h3>consume</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(queue);
    my $q = queue();
    $q-&gt;add(sub { print &quot;Hello 2! &quot; });
    $q-&gt;add(process sub { print &quot;Hello 2! &quot; });
    $q-&gt;consume; # executes and exhaust the processes
</pre>
<p>Starts the processes and empties the queue. Note: maximum_processes can be set both to the pool (number of process to be run in parallel), and for the queue (that gets exhausted during the consume() phase).</p>

<pre>    $q-&gt;pool-&gt;maximum_processes(2); # Max 2 processes in parallel
    $q-&gt;queue-&gt;maximum_processes(10); # Max queue is 10
</pre> <h3>exhausted</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(queue);
    my $q = queue();
    $q-&gt;add(sub { print &quot;Hello 2! &quot; });
    $q-&gt;add(process sub { print &quot;Hello 2! &quot; });
    $q-&gt;consume; # executes and exhaust the processes
    $q-&gt;exhausted; # 1
</pre>
<p>Returns 1 if the queue is exhausted.</p> <h2>ENVIRONMENT</h2>
<p>You can set the MOJO_PROCESS_MAXIMUM_PROCESSES environment variable to specify the the maximum number of processes allowed in the pool and the queue, that are Mojo::IOLoop::ReadWriteProcess::Pool instances.</p>

<pre>    MOJO_PROCESS_MAXIMUM_PROCESSES=10000
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
