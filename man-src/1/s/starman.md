---
title: "starman(1)"
name: "starman"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starman/"
description: "starman – Starman launcher"
---

<p>starman – Starman launcher</p> <h2>SYNOPSIS</h2>
<pre><code>  starman --listen :5001 --listen /tmp/starman.sock
  starman --workers 32 --port 8080</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-l, --listen</dt> 
<dd> <pre>  --listen HOST:PORT --listen :PORT --listen UNIX_SOCKET
  --listen HOST:PORT:ssl
    </pre> <p>Specifies the TCP address, ports and UNIX domain sockets to bind to wait for requests. You can repeat as many times as you want and mix TCP and UNIX domain sockets.</p> <p>For TCP sockets you can append &quot;:ssl&quot; after the port to specify that connections on that port should use SSL. Note that the SSL support is experimental and hasn't been widely tested.</p> <p>Defaults to any IP address and port 5000.</p> </dd> 
<dt>--host</dt> 
<dd> <pre>  --host 127.0.0.1
    </pre> <p>Specifies the address to bind.</p> <p>This option is for compatibility with plackup and you're recommended to use &quot;--listen&quot; instead.</p> </dd> 
<dt>--port</dt> 
<dd> <pre>  --port 8080
    </pre> <p>Specifies the port to bind.</p> <p>This option is for compatibility with plackup and you're recommended to use &quot;--listen&quot; instead.</p> </dd> 
<dt>-S, --socket</dt> 
<dd> <pre>  -S /tmp/starman.sock
    </pre> <p>Specifies the path to UNIX domain socket to bind.</p> <p>This option is for compatibility with plackup and you're recommended to use &quot;--listen&quot; instead.</p> </dd> 
<dt>--workers</dt> 
<dd>Specifies the size of the worker pool. Defaults to 5. <p>Starman by default sets up other spare server configuration based on this workers value, making sure there are <b>always only</b> &quot;N&quot; worker processes running. So even if there're no idle workers, Starman won't spawn off spare processes since that's mostly what you want to do by fine tuning the memory usage etc. in the production environment.</p> </dd> 
<dt>--backlog</dt> 
<dd>Specifies the backlog size (listen queue size) of listener sockets. Defaults to 1024. <p>On production systems, setting a very low value can allow failover on frontend proxy (like nginx) to happen more quickly, if you have multiple Starman clusters.</p> <p>If you're doing simple benchmarks and getting connection errors, increasing this parameter can help avoid them. You should also consider increasing &quot;net.core.somaxconn&quot;. Note that this is not recommended for real production systems if you have another cluster to failover (see above).</p> </dd> 
<dt>--max-requests</dt> 
<dd>Number of requests to process per one worker process. Defaults to 1000.</dd> 
<dt>--preload-app</dt> 
<dd>This option lets Starman preload the specified PSGI application in the master parent process before preforking children. This allows memory savings with copy-on-write memory management. When not set (default), forked children load the application in the initialization hook. <p>Enabling this option can cause bad things to happen when resources like sockets or database connections are opened at load time by the master process and shared by multiple children.</p> <p>Since Starman 0.2000, this option defaults to false, and you should explicitly set this option to preload the application in the master process.</p> <p>Alternatively, you can use the &quot;-M&quot; command line option (plackup's common option) to preload the <i>modules</i> rather than the &lt;application&gt; itself.</p>  <pre>  starman -MCatalyst -MDBIx::Class myapp.psgi
    </pre> <p>will load the modules in the master process for memory savings with CoW, but the actual loading of &quot;myapp.psgi&quot; is done per child, making management of resources such as database connections safer.</p> <p>If you enable this option, sending a &quot;HUP&quot; signal to the master process <i>will not</i> pick up any code changes you make. See &quot;SIGNALS&quot; for details.</p> </dd> 
<dt>--disable-keepalive</dt> 
<dd>Disable Keep-alive persistent connections. It is a useful workaround if you run Starman behind a broken frontend proxy that tries to pool more connections than there are backend workers (i.e. Apache mpm_prefork + mod_proxy).</dd> 
<dt>--keepalive-timeout</dt> 
<dd>The number of seconds Starman will wait for a subsequent request before closing the connection if Keep-alive persistent connections are enabled. Setting this to a high value may cause performance problems in heavily loaded servers. The higher the timeout, the more backend workers will be kept occupied waiting on connections with idle clients. <p>Defaults to 1.</p> </dd> 
<dt>--read-timeout</dt> 
<dd>The number of seconds Starman will wait for a request on a new connection before closing it. Setting this to a high value may cause performance problems in heavily loaded servers. The higher the timeout, the more backend workers will be kept occupied waiting on connections with idle clients. You may need this if your proxy / load balancer likes to keep a pool of open connections while waiting for clients (eg. Amazon ELB). <p>Defaults to 5.</p> </dd> 
<dt>--user</dt> 
<dd>To listen on a low-numbered (&lt;1024) port, it will be necessary to start the server as root. Use the &quot;--user&quot; option to specify a userid or username that the server process should switch to after binding to the port. <p>Defaults to the current userid.</p> </dd> 
<dt>--group</dt> 
<dd>Specify the group id or group name that the server should switch to after binding to the port. This option is usually used with &quot;--user&quot;. <p>Defaults to the current group id.</p> </dd> 
<dt>--pid</dt> 
<dd>Specify the pid file path. Use it with &quot;-D|--daemonize&quot; option, described in &quot;plackup -h&quot;.</dd> 
<dt>--error-log</dt> 
<dd>Specify the pathname of a file where the error log should be written. This enables you to still have access to the errors when using &quot;--daemonize&quot;.</dd> 
<dt>--ssl-cert</dt> 
<dd>Specify the path to the SSL certificate file.</dd> 
<dt>--ssl-key</dt> 
<dd>Specify the path to the SSL key file.</dd> 
<dt>--enable-ssl</dt> 
<dd>Enable SSL on <i>all</i> TCP sockets. This is an experimental feature.</dd> 
<dt>--disable-proctitle</dt> 
<dd>Disable the behavior to set proctitle to &quot;starman (master)&quot; and &quot;starman (worker)&quot; respectively on master and workers.</dd>
</dl>
<p>Starman passes through other options given to Plack::Runner, the common backend that plackup uses, so most options explained in &quot;plackup -h&quot; (such as &quot;--access-log&quot; or &quot;--daemonize&quot;) work fine in starman, too.</p>
<p>Setting the environment variable &quot;STARMAN_DEBUG&quot; to 1 makes the Starman server run in debug mode.</p> <h2>SIGNALS</h2>
<dl> 
<dt>HUP</dt> 
<dd>Sending &quot;HUP&quot; signal to the master process will restart all the workers gracefully (meaning the currently running requests will shut down once the request is complete), and by default, the workers will pick up the code changes you make by reloading the application. <p>If you enable &quot;--preload-app&quot; option, however, the code will be only loaded in the startup process and will not pick up the code changes you made. If you want to preload the app <i>and</i> do graceful restarts by reloading the code changes, you're recommended to use Server::Starter, configured to send &quot;QUIT&quot; signal when superdaemon received &quot;HUP&quot;, i.e:</p>  <pre>    start_server --interval 5 --port 8080 --signal-on-hup=QUIT -- \
      starman --preload-app myapp.psgi
    </pre> <p>You will then send the HUP signal to &quot;start_server&quot; process to gracefully reload the starman cluster (master and workers).</p> <p>With Server::Starter 0.12 or later, you should also be able to set &quot;--signal-on-term&quot; to QUIT so that you can safely shutdown Starman first and then stop the &quot;start_server&quot; daemon process as well.</p> </dd> 
<dt>TTIN, TTOU</dt> 
<dd>Sending &quot;TTIN&quot; signal to the master process will dynamically increase the number of workers, and &quot;TTOU&quot; signal will decrease it.</dd> 
<dt>INT, TERM</dt> 
<dd>Sending &quot;INT&quot; or &quot;TERM&quot; signal to the master process will kill all the workers immediately and shut down the server.</dd> 
<dt>QUIT</dt> 
<dd>Sending &quot;QUIT&quot; signal to the master process will gracefully shutdown the workers (meaning the currently running requests will shut down once the request is complete).</dd>
</dl> <h2>RELOADING THE APPLICATION</h2>
<p>You're recommended to use signals (see above) to reload the application, and are strongly discouraged to use &quot;-r&quot; or &quot;-R&quot; (reloading flag) from plackup. These options will make a separate directory watcher process, and makes your life difficult if you want to combine with other process daemon tools such as Server::Starter.</p> <h2>DIFFERENCES WITH PLACKUP</h2>
<p>&quot;starman&quot; executable is basically the equivalent of using &quot;plackup&quot; with &quot;Starman&quot; server handler i.e. &quot;plackup -s Starman&quot;, except that &quot;starman&quot; delay loads the application with the Delayed loader by default, which can be disabled with &quot;--preload-app&quot;.</p>
<p>&quot;starman&quot; command also automatically sets the environment (&quot;-E&quot;) to the value of <i>deployment</i>.</p>
<p>You're recommended to use &quot;starman&quot; unless there's a reason to stick to &quot;plackup&quot; for compatibility.</p> <h2>SEE ALSO</h2>
<p>Starman</p>
