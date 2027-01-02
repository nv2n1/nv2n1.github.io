---
title: "start_server(1)"
name: "start_server"
section: "1"
letter: "s"
url: "/docs/linux/man/1-start_server/"
description: "start_server – a superdaemon for hot-deploying server programs"
---

<p>start_server – a superdaemon for hot-deploying server programs</p> <h2>SYNOPSIS</h2>
<pre><code>  start_server [options] -- server-prog server-arg1 server-arg2 ...
  # start Plack using Starlet listening at TCP port 8000
  start_server --port=8000 -- plackup -s Starlet --max-workers=100 index.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This script is a frontend of Server::Starter. For more information please refer to the documentation of the module.</p> <h2>OPTIONS</h2> <h3>--port=(port|host:port|port=fd|host:port=fd)</h3>
<p>TCP port to listen to (if omitted, will not bind to any ports)</p>
<p>If host is not specified, then the program will bind to the default address of IPv4 (&quot;0.0.0.0&quot;). Square brackets should be used to specify an IPv6 address (e.g. --port=[::1]:8080)</p>
<p>If fd is specified, then start_server allocates the socket at the given number.</p>
<p>The command binds to UDP ports if the port numbers are prefixed by &quot;u&quot; (e.g., --port=u443).</p> <h3>--path=path</h3>
<p>path at where to listen using unix socket (optional)</p> <h3>--dir=path</h3>
<p>working directory, start_server do chdir to before exec (optional)</p> <h3>--interval=seconds</h3>
<p>minimum interval to respawn the server program (default: 1)</p> <h3>--signal-on-hup=SIGNAL</h3>
<p>name of the signal to be sent to the server process when start_server receives a SIGHUP (default: SIGTERM). If you use this option, be sure to also use &quot;--signal-on-term&quot; below.</p> <h3>--signal-on-term=SIGNAL</h3>
<p>name of the signal to be sent to the server process when start_server receives a SIGTERM (default: SIGTERM)</p> <h3>--pid-file=filename</h3>
<p>if set, writes the process id of the start_server process to the file</p> <h3>--status-file=filename</h3>
<p>if set, writes the status of the server process(es) to the file</p> <h3>--envdir=ENVDIR</h3>
<p>directory that contains environment variables to the server processes and superdaemon. It is inspired by &quot;envdir&quot; in &quot;daemontools&quot;. This can be overwritten by environment variable &quot;ENVDIR&quot;.</p> <h3>--log-file=file</h3> <h3>--log-file=&quot;| cmd args...&quot;</h3>
<p>if set, redirects STDOUT and STDERR to given file or command</p> <h3>--daemonize</h3>
<p>deamonizes the server (by doing fork,setsid,fork). Must be used together with &quot;--log-file&quot;.</p> <h3>--enable-auto-restart</h3>
<p>enables automatic restart by time. This can be overwritten by environment variable &quot;ENABLE_AUTO_RESTART&quot;.</p> <h3>--auto-restart-interval=seconds</h3>
<p>automatic restart interval (default 360). It is used with &quot;--enable-auto-restart&quot; option. This can be overwritten by environment variable &quot;AUTO_RESTART_INTERVAL&quot;.</p> <h3>--kill-old-delay=seconds</h3>
<p>time to suspend to send a signal to the old worker. The default value is 5 when &quot;--enable-auto-restart&quot; is set, 0 otherwise. This can be overwritten by environment variable &quot;KILL_OLD_DELAY&quot;.</p> <h3>--backlog=size</h3>
<p>specifies a listen backlog parameter, whose default is SOMAXCONN (usually 128 on Linux). While SOMAXCONN is enough for most loads, large backlog is required for heavy loads.</p> <h3>--restart</h3>
<p>this is a wrapper command that reads the pid of the start_server process from --pid-file, sends SIGHUP to the process and waits until the server(s) of the older generation(s) die by monitoring the contents of the --status-file</p> <h3>--stop</h3>
<p>this is a wrapper command that reads the pid of the start_server process from --pid-file, sends SIGTERM to the process.</p> <h3>--help</h3>
<p>prints this help</p> <h3>--version</h3>
<p>prints the version number</p> <h2>AUTHOR</h2>
<p>Kazuho Oku</p> <h2>SEE ALSO</h2>
<p>Server::Starter</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
