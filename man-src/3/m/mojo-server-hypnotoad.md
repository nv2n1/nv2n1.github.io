---
title: "Mojo::Server::Hypnotoad(3)"
name: "mojo-server-hypnotoad"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-hypnotoad/"
description: "Mojo::Server::Hypnotoad – A production web serv...ALL GLORY TO THE HYPNOTOAD!"
---

<p>Mojo::Server::Hypnotoad – A production web serv...ALL GLORY TO THE HYPNOTOAD!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::Hypnotoad;
  my $hypnotoad = Mojo::Server::Hypnotoad-&gt;new;
  $hypnotoad-&gt;run('/home/sri/myapp.pl');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Hypnotoad is a full featured, UNIX optimized, pre-forking non-blocking I/O HTTP and WebSocket server, built around the very well tested and reliable Mojo::Server::Prefork, with IPv6, TLS, SNI, UNIX domain socket, Comet (long polling), keep-alive, multiple event loop and hot deployment support that just works. Note that the server uses signals for process management, so you should avoid modifying signal handlers in your applications.</p>
<p>To start applications with it you can use the hypnotoad script, which listens on port 8080, automatically daemonizes the server process and defaults to &quot;production&quot; mode for Mojolicious and Mojolicious::Lite applications.</p>

<pre>  $ hypnotoad ./myapp.pl
</pre>
<p>You can run the same command again for automatic hot deployment.</p>

<pre>  $ hypnotoad ./myapp.pl
  Starting hot deployment for Hypnotoad server 31841.
</pre>
<p>This second invocation will load the application again, detect the process id file with it, and send a &quot;USR2&quot; signal to the already running server.</p>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (2.009+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>MANAGER SIGNALS</h2>
<p>The Mojo::Server::Hypnotoad manager process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Shut down server immediately.</p> <h3>QUIT</h3>
<p>Shut down server gracefully.</p> <h3>TTIN</h3>
<p>Increase worker pool by one.</p> <h3>TTOU</h3>
<p>Decrease worker pool by one.</p> <h3>USR2</h3>
<p>Attempt zero downtime software upgrade (hot deployment) without losing any incoming connections.</p>

<pre>  Manager (old)
  |- Worker [1]
  |- Worker [2]
  |- Worker [3]
  |- Worker [4]
  +- Manager (new)
     |- Worker [1]
     |- Worker [2]
     |- Worker [3]
     +- Worker [4]
</pre>
<p>The new manager will automatically send a &quot;QUIT&quot; signal to the old manager and take over serving requests after starting up successfully.</p> <h2>WORKER SIGNALS</h2>
<p>Mojo::Server::Hypnotoad worker processes can be controlled at runtime with the following signals.</p> <h3>QUIT</h3>
<p>Stop worker gracefully.</p> <h2>SETTINGS</h2>
<p>Mojo::Server::Hypnotoad can be configured with the following settings, see &quot;Hypnotoad&quot; in Mojolicious::Guides::Cookbook for examples.</p> <h3>accepts</h3>
<pre>  accepts =&gt; 100
</pre>
<p>Maximum number of connections a worker is allowed to accept, before stopping gracefully and then getting replaced with a newly started worker, defaults to the value of &quot;accepts&quot; in Mojo::Server::Prefork. Setting the value to 0 will allow workers to accept new connections indefinitely. Note that up to half of this value can be subtracted randomly to improve load balancing, and to make sure that not all workers restart at the same time.</p> <h3>backlog</h3>
<pre>  backlog =&gt; 128
</pre>
<p>Listen backlog size, defaults to the value of &quot;backlog&quot; in Mojo::Server::Daemon.</p> <h3>clients</h3>
<pre>  clients =&gt; 100
</pre>
<p>Maximum number of accepted connections each worker process is allowed to handle concurrently, before stopping to accept new incoming connections, defaults to the value of &quot;max_connections&quot; in Mojo::IOLoop. Note that high concurrency works best with applications that perform mostly non-blocking operations, to optimize for blocking operations you can decrease this value and increase &quot;workers&quot; instead for better performance.</p> <h3>graceful_timeout</h3>
<pre>  graceful_timeout =&gt; 15
</pre>
<p>Maximum amount of time in seconds stopping a worker gracefully may take before being forced, defaults to the value of &quot;graceful_timeout&quot; in Mojo::Server::Prefork. Note that this value should usually be a little larger than the maximum amount of time you expect any one request to take.</p> <h3>heartbeat_interval</h3>
<pre>  heartbeat_interval =&gt; 3
</pre>
<p>Heartbeat interval in seconds, defaults to the value of &quot;heartbeat_interval&quot; in Mojo::Server::Prefork.</p> <h3>heartbeat_timeout</h3>
<pre>  heartbeat_timeout =&gt; 2
</pre>
<p>Maximum amount of time in seconds before a worker without a heartbeat will be stopped gracefully, defaults to the value of &quot;heartbeat_timeout&quot; in Mojo::Server::Prefork. Note that this value should usually be a little larger than the maximum amount of time you expect any one operation to block the event loop.</p> <h3>inactivity_timeout</h3>
<pre>  inactivity_timeout =&gt; 10
</pre>
<p>Maximum amount of time in seconds a connection with an active request can be inactive before getting closed, defaults to the value of &quot;inactivity_timeout&quot; in Mojo::Server::Daemon. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>keep_alive_timeout</h3>
<pre>  keep_alive_timeout =&gt; 10
</pre>
<p>Maximum amount of time in seconds a connection without an active request can be inactive before getting closed, defaults to the value of &quot;keep_alive_timeout&quot; in Mojo::Server::Daemon. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>listen</h3>
<pre>  listen =&gt; ['http://*:80']
</pre>
<p>Array reference with one or more locations to listen on, defaults to &quot;http://*:8080&quot;. See also &quot;listen&quot; in Mojo::Server::Daemon for more examples.</p> <h3>pid_file</h3>
<pre>  pid_file =&gt; '/var/run/hypnotoad.pid'
</pre>
<p>Full path to process id file, defaults to &quot;hypnotoad.pid&quot; in the same directory as the application. Note that this value can only be changed after the server has been stopped.</p> <h3>proxy</h3>
<pre>  proxy =&gt; 1
</pre>
<p>Activate reverse proxy support, which allows for the &quot;X-Forwarded-For&quot; and &quot;X-Forwarded-Proto&quot; headers to be picked up automatically, defaults to the value of &quot;reverse_proxy&quot; in Mojo::Server.</p> <h3>requests</h3>
<pre>  requests =&gt; 50
</pre>
<p>Number of keep-alive requests per connection, defaults to the value of &quot;max_requests&quot; in Mojo::Server::Daemon.</p> <h3>spare</h3>
<pre>  spare =&gt; 4
</pre>
<p>Temporarily spawn up to this number of additional workers if there is a need, defaults to the value of &quot;spare&quot; in Mojo::Server::Prefork. This allows for new workers to be started while old ones are still shutting down gracefully, drastically reducing the performance cost of worker restarts.</p> <h3>trusted_proxies</h3>
<pre>  trusted_proxies =&gt; ['10.0.0.0/8', '127.0.0.1', '172.16.0.0/12', '192.168.0.0/16', 'fc00::/7']
</pre>
<p>Trusted reverse proxies, addresses or networks in CIDR form.</p> <h3>upgrade_timeout</h3>
<pre>  upgrade_timeout =&gt; 45
</pre>
<p>Maximum amount of time in seconds a zero downtime software upgrade may take before getting canceled, defaults to 180.</p> <h3>workers</h3>
<pre>  workers =&gt; 10
</pre>
<p>Number of worker processes, defaults to the value of &quot;workers&quot; in Mojo::Server::Prefork. A good rule of thumb is two worker processes per CPU core for applications that perform mostly non-blocking operations, blocking operations often require more and benefit from decreasing concurrency with &quot;clients&quot; (often as low as 1). Note that during zero downtime software upgrades there will be twice as many workers active for a short amount of time.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Hypnotoad implements the following attributes.</p> <h3>prefork</h3>
<pre>  my $prefork = $hypnotoad-&gt;prefork;
  $hypnotoad  = $hypnotoad-&gt;prefork(Mojo::Server::Prefork-&gt;new);
</pre>
<p>Mojo::Server::Prefork object this server manages.</p> <h3>upgrade_timeout</h3>
<pre>  my $timeout = $hypnotoad-&gt;upgrade_timeout;
  $hypnotoad  = $hypnotoad-&gt;upgrade_timeout(15);
</pre>
<p>Maximum amount of time in seconds a zero downtime software upgrade may take before getting canceled, defaults to 180.</p> <h2>METHODS</h2>
<p>Mojo::Server::Hypnotoad inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>configure</h3>
<pre>  $hypnotoad-&gt;configure('hypnotoad');
</pre>
<p>Configure server from application settings.</p> <h3>run</h3>
<pre>  $hypnotoad-&gt;run('script/my_app');
</pre>
<p>Run server for application and wait for &quot;MANAGER SIGNALS&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
