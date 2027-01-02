---
title: "Mojo::IOLoop::ReadWriteProcess::Pool(3)"
name: "mojo-ioloop-readwriteprocess-pool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-pool/"
description: "Mojo::IOLoop::ReadWriteProcess::Pool – Pool of Mojo::IOLoop::ReadWriteProcess objects."
---

<p>Mojo::IOLoop::ReadWriteProcess::Pool – Pool of Mojo::IOLoop::ReadWriteProcess objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess qw(parallel);
    my $n_proc = 20;
    my $fired;
    my $p = parallel sub { print "Hello world\n"; } =&gt; $n_proc;
    # Subscribe to all "stop" events in the pool
    $p-&gt;once(stop =&gt; sub { $fired++; });
    # Start all processes belonging to the pool
    $p-&gt;start();
    # Receive the process output
    $p-&gt;each(sub { my $p = shift; $p-&gt;getline(); });
    $p-&gt;wait_stop;
    # Get the last one! (it's a Mojo::Collection!)
    $p-&gt;last()-&gt;stop();</code></pre><h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Pool inherits all methods from Mojo::Collection and implements the following new ones. Note: It proxies all the other methods of Mojo::IOLoop::ReadWriteProcess for the whole process group.</p> <h3>get</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(parallel);
    my $pool = parallel(sub { print &quot;Hello&quot; } =&gt; 5);
    $pool-&gt;get(4);
</pre>
<p>Get the element specified in the pool (starting from 0).</p> <h3>add</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(pool);
    my $pool = pool(maximum_processes =&gt; 2);
    $pool-&gt;add(sub { print &quot;Hello 2! &quot; });
</pre>
<p>Add the element specified in the pool.</p> <h3>remove</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(parallel);
    my $pool = parallel(sub { print &quot;Hello&quot; } =&gt; 5);
    $pool-&gt;remove(4);
</pre>
<p>Remove the element specified in the pool.</p> <h3>maximum_processes</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(parallel);
    my $pool = parallel(sub { print &quot;Hello&quot; } =&gt; 5);
    $pool-&gt;maximum_processes(30);
    $pool-&gt;add(...);
</pre>
<p>Prevent from adding processes to the pool. If we reach &quot;maximum_processes&quot; number of processes, add() will refuse to add more to the pool.</p> <h2>ENVIRONMENT</h2>
<p>You can set the MOJO_PROCESS_MAXIMUM_PROCESSES environment variable to specify the the maximum number of processes allowed in Mojo::IOLoop::ReadWriteProcess instances.</p>

<pre>    MOJO_PROCESS_MAXIMUM_PROCESSES=10000
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
