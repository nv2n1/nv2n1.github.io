---
title: "Mojo::Server::Prefork(3)"
name: "mojo-server-prefork"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-prefork/"
description: "Mojo::Server::Prefork – Pre-forking non-blocking I/O HTTP and WebSocket server"
---

<p>Mojo::Server::Prefork – Pre-forking non-blocking I/O HTTP and WebSocket server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::Prefork;
  my $prefork = Mojo::Server::Prefork-&gt;new(listen =&gt; ['http://*:8080']);
  $prefork-&gt;unsubscribe('request')-&gt;on(request =&gt; sub ($prefork, $tx) {
    # Request
    my $method = $tx-&gt;req-&gt;method;
    my $path   = $tx-&gt;req-&gt;url-&gt;path;
    # Response
    $tx-&gt;res-&gt;code(200);
    $tx-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $tx-&gt;res-&gt;body("$method request for $path!");
    # Resume transaction
    $tx-&gt;resume;
  });
  $prefork-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Prefork is a full featured, UNIX optimized, pre-forking non-blocking I/O HTTP and WebSocket server, built around the very well tested and reliable Mojo::Server::Daemon, with IPv6, TLS, SNI, UNIX domain socket, Comet (long polling), keep-alive and multiple event loop support. Note that the server uses signals for process management, so you should avoid modifying signal handlers in your applications.</p>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (1.84+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>MANAGER SIGNALS</h2>
<p>The Mojo::Server::Prefork manager process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Shut down server immediately.</p> <h3>QUIT</h3>
<p>Shut down server gracefully.</p> <h3>TTIN</h3>
<p>Increase worker pool by one.</p> <h3>TTOU</h3>
<p>Decrease worker pool by one.</p> <h2>WORKER SIGNALS</h2>
<p>Mojo::Server::Prefork worker processes can be controlled at runtime with the following signals.</p> <h3>QUIT</h3>
<p>Stop worker gracefully.</p> <h2>EVENTS</h2>
<p>Mojo::Server::Prefork inherits all events from Mojo::Server::Daemon and can emit the following new ones.</p> <h3>finish</h3>
<pre>  $prefork-&gt;on(finish =&gt; sub ($prefork, $graceful) {...});
</pre>
<p>Emitted when the server shuts down.</p>

<pre>  $prefork-&gt;on(finish =&gt; sub ($prefork, $graceful) {
    say $graceful ? 'Graceful server shutdown' : 'Server shutdown';
  });
</pre> <h3>heartbeat</h3>
<pre>  $prefork-&gt;on(heartbeat =&gt; sub ($prefork, $pid) {...});
</pre>
<p>Emitted when a heartbeat message has been received from a worker.</p>

<pre>  $prefork-&gt;on(heartbeat =&gt; sub ($prefork, $pid) { say &quot;Worker $pid has a heartbeat&quot; });
</pre> <h3>reap</h3>
<pre>  $prefork-&gt;on(reap =&gt; sub ($prefork, $pid) {...});
</pre>
<p>Emitted when a child process exited.</p>

<pre>  $prefork-&gt;on(reap =&gt; sub ($prefork, $pid) { say &quot;Worker $pid stopped&quot; });
</pre> <h3>spawn</h3>
<pre>  $prefork-&gt;on(spawn =&gt; sub ($prefork, $pid) {...});
</pre>
<p>Emitted when a worker process is spawned.</p>

<pre>  $prefork-&gt;on(spawn =&gt; sub ($prefork, $pid) { say &quot;Worker $pid started&quot; });
</pre> <h3>wait</h3>
<pre>  $prefork-&gt;on(wait =&gt; sub ($prefork) {...});
</pre>
<p>Emitted when the manager starts waiting for new heartbeat messages.</p>

<pre>  $prefork-&gt;on(wait =&gt; sub ($prefork) {
    my $workers = $prefork-&gt;workers;
    say &quot;Waiting for heartbeat messages from $workers workers&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Prefork inherits all attributes from Mojo::Server::Daemon and implements the following new ones.</p> <h3>accepts</h3>
<pre>  my $accepts = $prefork-&gt;accepts;
  $prefork    = $prefork-&gt;accepts(100);
</pre>
<p>Maximum number of connections a worker is allowed to accept, before stopping gracefully and then getting replaced with a newly started worker, passed along to &quot;max_accepts&quot; in Mojo::IOLoop, defaults to 10000. Setting the value to 0 will allow workers to accept new connections indefinitely. Note that up to half of this value can be subtracted randomly to improve load balancing, and to make sure that not all workers restart at the same time.</p> <h3>cleanup</h3>
<pre>  my $bool = $prefork-&gt;cleanup;
  $prefork = $prefork-&gt;cleanup($bool);
</pre>
<p>Delete &quot;pid_file&quot; automatically once it is not needed anymore, defaults to a true value.</p> <h3>graceful_timeout</h3>
<pre>  my $timeout = $prefork-&gt;graceful_timeout;
  $prefork    = $prefork-&gt;graceful_timeout(15);
</pre>
<p>Maximum amount of time in seconds stopping a worker gracefully may take before being forced, defaults to 120. Note that this value should usually be a little larger than the maximum amount of time you expect any one request to take.</p> <h3>heartbeat_interval</h3>
<pre>  my $interval = $prefork-&gt;heartbeat_interval;
  $prefork     = $prefork-&gt;heartbeat_interval(3);
</pre>
<p>Heartbeat interval in seconds, defaults to 5.</p> <h3>heartbeat_timeout</h3>
<pre>  my $timeout = $prefork-&gt;heartbeat_timeout;
  $prefork    = $prefork-&gt;heartbeat_timeout(2);
</pre>
<p>Maximum amount of time in seconds before a worker without a heartbeat will be stopped gracefully, defaults to 50. Note that this value should usually be a little larger than the maximum amount of time you expect any one operation to block the event loop.</p> <h3>pid_file</h3>
<pre>  my $file = $prefork-&gt;pid_file;
  $prefork = $prefork-&gt;pid_file('/tmp/prefork.pid');
</pre>
<p>Full path of process id file, defaults to &quot;prefork.pid&quot; in a temporary directory.</p> <h3>spare</h3>
<pre>  my $spare = $prefork-&gt;spare;
  $prefork  = $prefork-&gt;spare(4);
</pre>
<p>Temporarily spawn up to this number of additional workers if there is a need, defaults to 2. This allows for new workers to be started while old ones are still shutting down gracefully, drastically reducing the performance cost of worker restarts.</p> <h3>workers</h3>
<pre>  my $workers = $prefork-&gt;workers;
  $prefork    = $prefork-&gt;workers(10);
</pre>
<p>Number of worker processes, defaults to 4. A good rule of thumb is two worker processes per CPU core for applications that perform mostly non-blocking operations, blocking operations often require more and benefit from decreasing concurrency with &quot;max_clients&quot; in Mojo::Server::Daemon (often as low as 1).</p> <h2>METHODS</h2>
<p>Mojo::Server::Prefork inherits all methods from Mojo::Server::Daemon and implements the following new ones.</p> <h3>check_pid</h3>
<pre>  my $pid = $prefork-&gt;check_pid;
</pre>
<p>Get process id for running server from &quot;pid_file&quot; or delete it if server is not running.</p>

<pre>  say 'Server is not running' unless $prefork-&gt;check_pid;
</pre> <h3>ensure_pid_file</h3>
<pre>  $prefork-&gt;ensure_pid_file($pid);
</pre>
<p>Ensure &quot;pid_file&quot; exists.</p> <h3>healthy</h3>
<pre>  my $healthy = $prefork-&gt;healthy;
</pre>
<p>Number of currently active worker processes with a heartbeat.</p> <h3>run</h3>
<pre>  $prefork-&gt;run;
</pre>
<p>Run server and wait for &quot;MANAGER SIGNALS&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
