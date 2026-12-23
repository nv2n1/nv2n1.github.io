---

title: "haproxy(1)"
name: "haproxy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haproxy/"
description: "haproxy – fast and reliable http reverse proxy and load balancer"
---

<p>HAProxy – fast and reliable http reverse proxy and load balancer</p>
 <h2>SYNOPSIS</h2>
<pre><code>haproxy -f &lt;configuration file|dir&gt;
    [-L &lt;name&gt;] [-n maxconn] [-N maxconn]
    [-C &lt;dir&gt;] [-v|-vv] [-d] [-D] [-W] [-Ws] [-q] [-V] [-c]
    [-p &lt;pidfile&gt;] [-dk] [-ds] [-de] [-dp] [-db]
    [-dM[&lt;byte&gt;]] [-m &lt;megs&gt;] [-x &lt;unix_socket&gt;]
    [{-sf|-st} pidlist...]</code></pre><h2>DESCRIPTION</h2>
<p>HAProxy is a TCP/HTTP reverse proxy which is particularly suited for high availability environments. Indeed, it can: <br/> - route HTTP requests depending on statically assigned cookies ; <br/> - spread the load among several servers while assuring server <br/> persistence through the use of HTTP cookies ; <br/> - switch to backup servers in the event a main one fails ; <br/> - accept connections to special ports dedicated to service <br/> monitoring ; <br/> - stop accepting connections without breaking existing ones ; <br/> - add/modify/delete HTTP headers both ways ; <br/> - block requests matching a particular pattern ; <br/> - hold clients to the right application server depending on <br/> application cookies <br/> - report detailed status as HTML pages to authenticated users from an <br/> URI intercepted from the application.</p>
<p>It needs very little resource. Its event-driven architecture allows it to easily handle thousands of simultaneous connections on hundreds of instances without risking the system's stability.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f &lt;configuration file|dir&gt;</b></dt> 
<dd>Specify configuration file or directory path. If the argument is a directory the files (and only files) it contains are added in lexical order (using LC_COLLATE=C) ; only non hidden files with &quot;.cfg&quot; extension are added.  </dd> 
<dt><b>-L &lt;name&gt;</b></dt> 
<dd>Set the local instance's peer name. Peers are defined in the <b>peers</b> configuration section and used for syncing stick tables between different instances. If this option is not specified, the local hostname is used as peer name. This name is exported in the $HAPROXY_LOCALPEER environment variable and can be used in the configuration file.  </dd> 
<dt><b>-n &lt;maxconn&gt;</b></dt> 
<dd>Set the high limit for the total number of simultaneous connections.  </dd> 
<dt><b>-N &lt;maxconn&gt;</b></dt> 
<dd>Set the high limit for the per-listener number of simultaneous connections.  </dd> 
<dt><b>-C &lt;dir&gt;</b></dt> 
<dd>Change directory to &lt;<i>dir</i>&gt; before loading any files.  </dd> 
<dt><b>-v</b></dt> 
<dd>Display HAProxy's version.  </dd> 
<dt><b>-vv</b></dt> 
<dd>Display HAProxy's version and all build options.  </dd> 
<dt><b>-d</b></dt> 
<dd>Start in foreground with debugging mode enabled. When the proxy runs in this mode, it dumps every connections, disconnections, timestamps, and HTTP headers to stdout. This should NEVER be used in an init script since it will prevent the system from starting up.  </dd> 
<dt><b>-D</b></dt> 
<dd>Start in daemon mode.  </dd> 
<dt><b>-W</b></dt> 
<dd>Start in master-worker mode. Could be used either with foreground or daemon mode.  </dd> 
<dt><b>-Ws</b></dt> 
<dd>Start in master-worker mode with systemd notify support. It tells systemd when the process is ready. This mode forces foreground.  </dd> 
<dt><b>-q</b></dt> 
<dd>Disable messages on output.  </dd> 
<dt><b>-V</b></dt> 
<dd>Displays messages on output even when -q or 'quiet' are specified. Some information about pollers and config file are displayed during startup.  </dd> 
<dt><b>-c</b></dt> 
<dd>Only checks config file and exits with code 0 if no error was found, or exits with code 1 if a syntax error was found.  </dd> 
<dt><b>-p &lt;pidfile&gt;</b></dt> 
<dd>Ask the process to write down each of its children's pids to this file in daemon mode or ask the process to write down its master's pid to this file in master-worker mode.  </dd> 
<dt><b>-dk</b></dt> 
<dd>Disable use of <b>kqueue</b>(2). <b>kqueue</b>(2) is available only on BSD systems.  </dd> 
<dt><b>-dv</b></dt> 
<dd>Disable use of event ports. Event ports are available only on SunOS systems derived from Solaris 10 and later (including illumos systems).  </dd> 
<dt><b>-ds</b></dt> 
<dd>Disable use of speculative <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) is available only on Linux 2.6 and some custom Linux 2.4 systems.  </dd> 
<dt><b>-de</b></dt> 
<dd>Disable use of <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) is available only on Linux 2.6 and some custom Linux 2.4 systems.  </dd> 
<dt><b>-dp</b></dt> 
<dd>Disables use of <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2). <b><a href="/docs/linux/man/2-select/">select</a></b>(2) might be used instead.  </dd> 
<dt><b>-dS</b></dt> 
<dd>Disables use of <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), which is broken on older kernels.  </dd> 
<dt><b>-db</b></dt> 
<dd>Disables background mode (stays in foreground, useful for debugging). For debugging, the '-db' option is very useful as it temporarily disables daemon mode and multi-process mode. The service can then be stopped by simply pressing Ctrl-C, without having to edit the config nor run full debug.  </dd> 
<dt><b>-dM[&lt;byte&gt;]</b></dt> 
<dd>Initializes all allocated memory areas with the given &lt;<i>byte</i>&gt;. This makes it easier to detect bugs resulting from uninitialized memory accesses, at the expense of touching all allocated memory once. If &lt;<i>byte</i>&gt; is not specified, it defaults to 0x50 (ASCII 'P').  </dd> 
<dt><b>-m &lt;megs&gt;</b></dt> 
<dd>Enforce a memory usage limit to a maximum of &lt;megs&gt; megabytes.  </dd> 
<dt><b>-sf &lt;pidlist&gt;</b></dt> 
<dd>Send FINISH signal to the pids in pidlist after startup. The processes which receive this signal will wait for all sessions to finish before exiting. This option must be specified last, followed by any number of PIDs. Technically speaking, <b>SIGTTOU</b> and <b>SIGUSR1</b> are sent.  </dd> 
<dt><b>-st &lt;pidlist&gt;</b></dt> 
<dd>Send TERMINATE signal to the pids in pidlist after startup. The processes which receive this signal will terminate immediately, closing all active sessions. This option must be specified last, followed by any number of PIDs. Technically speaking, <b>SIGTTOU</b> and <b>SIGTERM</b> are sent.  </dd> 
<dt>-x &lt;unix_socket&gt;<b></b></dt> 
<dd>Attempt to connect to the unix socket, and retrieve all the listening sockets from the old process. Those sockets will then be used if possible instead of binding new ones.  </dd> 
<dt><b>-S &lt;bind&gt;[,&lt;bind options&gt;...]</b></dt> 
<dd>In master-worker mode, create a master CLI. This CLI will enable access to the CLI of every worker. Useful for debugging, it's a convenient way of accessing a leaving process.  </dd>
</dl> <h2>LOGGING</h2>
<p>Since HAProxy can run inside a chroot, it cannot reliably access /dev/log. For this reason, it uses the UDP protocol to send its logs to the server, even if it is the local server. People who experience trouble receiving logs should ensure that their syslog daemon listens to the UDP socket. Several Linux distributions which ship with syslogd from the sysklogd package have UDP disabled by default. The <b>-r</b> option must be passed to the daemon in order to enable UDP.</p>
 <h2>SIGNALS</h2>
<p>Some signals have a special meaning for the haproxy daemon. Generally, they are used between daemons and need not be used by the administrator.</p>
<dl> 
<dt>- <b>SIGUSR1</b></dt> 
<dd>Tells the daemon to stop all proxies and exit once all sessions are closed. It is often referred to as the &quot;soft-stop&quot; signal.</dd> 
<dt>- <b>SIGUSR2</b></dt> 
<dd>In master-worker mode, reloads the configuration and sends a soft-stop signal to old processes.</dd> 
<dt>- <b>SIGTTOU</b></dt> 
<dd>Tells the daemon to stop listening to all sockets. Used internally by <b>-sf</b> and <b>-st</b>.</dd> 
<dt>- <b>SIGTTIN</b></dt> 
<dd>Tells the daemon to restart listening to all sockets after a <b>SIGTTOU</b>. Used internally when there was a problem during hot reconfiguration.</dd> 
<dt>- <b>SIGINT</b> and <b>SIGTERM</b></dt> 
<dd>Both signals can be used to quickly stop the daemon.</dd> 
<dt>- <b>SIGHUP</b></dt> 
<dd>Dumps the status of all proxies and servers into the logs. Mostly used for trouble-shooting purposes.</dd> 
<dt>- <b>SIGQUIT</b></dt> 
<dd>Dumps information about memory pools on stderr. Mostly used for debugging purposes.</dd> 
<dt>- <b>SIGPIPE</b></dt> 
<dd>This signal is intercepted and ignored on systems without <b>MSG_NOSIGNAL</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>A much better documentation can be found in configuration.txt. On Debian systems, you can find this file in /usr/share/doc/haproxy/configuration.txt.gz.</p>
 <h2>AUTHOR</h2>
<p>HAProxy was written by Willy Tarreau. This man page was written by Arnaud Cornet and Willy Tarreau.</p>
