---
title: "pen(1)"
name: "pen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pen/"
description: "pen – Load balancer for udp and tcp based protocols"
---

<p>pen – Load balancer for udp and tcp based protocols</p>
 <h2>SYNOPSIS</h2>
<p>pen [-b sec] [-c N] [-e host:port] [-t sec] [-x N] [-j dir] [-u user] [-F cfgfile] [-l logfile] [-p file ] [-w file] [-C port|/path/to/socket] [-T sec] [-UHWXadfhrs] [-o option] [-E certfile] [-K keyfile] [-G cacertfile] [-A cacertdir] [-Z] [-R] [-L protocol] [host:]port|/path/to/socket h1[:p1[:maxc1[:hard1[:weight1[:prio1]]]]] [h2[:p2[:maxc2[:hard2[:weight2[:prio2]]]]]] ...</p><p>Windows only:</p><p>pen -i service_name</p><p>pen -u service_name</p><h2>EXAMPLE</h2>
<p>pen 80 www1:8000:10 www2:80:10 www3</p>
<p>Here three servers cooperate in a web server farm. Host www1 runs its web server on port 8000 and accepts a maximum of 10 simultaneous connections. Host www2 runs on port 80 and accepts 10 connections. Finally, www3 runs its web server on port 80 and allows an unlimited number of simultaneous connections.</p>
 <h2>DESCRIPTION</h2>
<p><i>Pen</i> is a load balancer for udp and tcp based protocols such as dns, http or smtp. It allows several servers to appear as one to the outside and automatically detects servers that are down and distributes clients among the available servers. This gives high availability and scalable performance.</p>
<p>The load balancing algorithm keeps track of clients and will try to send them back to the server they visited the last time. The client table has a number of slots (default 2048, settable through command-line arguments). When the table is full, the least recently used one will be thrown out to make room for the new one.</p>
<p>This is superior to a simple round-robin algorithm, which sends a client that connects repeatedly to different servers. Doing so breaks applications that maintain state between connections in the server, including most modern web applications.</p>
<p>When pen detects that a server is unavailable, it scans for another starting with the server after the most recently used one. That way we get load balancing and &quot;fair&quot; failover for free.</p>
<p>Correctly configured, pen can ensure that a server farm is always available, even when individual servers are brought down for maintenance or reconfiguration. The final single point of failure, pen itself, can be eliminated by running pen on several servers, using vrrp to decide which is active.</p>
<p>Sending pen a USR1 signal will make it print some useful statistics on stderr, even if debugging is disabled. If pen is running in the background (i.e. without the -f option), syslog is used rather than stderr. If the -w option is used, the statistics is saved in HTML format in the given file.</p>
<p>Sending pen a HUP signal will make it close and reopen the logfile, if logging is enabled, and reload the configuration file.</p>
<p>Rotate the log like this (assuming pen.log is the name of the logfile):</p>
<p>mv pen.log pen.log.1 kill -HUP `cat &lt;pidfile&gt;`</p>
<p>where &lt;pidfile&gt; is the file containing pen's process id, as written by the -p option.</p>
<p>Sending pen a TERM signal will make it exit cleanly, closing the log file and all open sockets.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-C <i>port|/path/to/socket</i></dt> 
<dd>Specifies a control port where the load balancer listens for commands. See penctl.1 for a list of the commands available. The protocol is unauthenticated and the administrator is expected to restrict access using an access control list (for connections over a network) or Unix file permissions (for a Unix domain socket). Pen will normally refuse to open the control port if running as root; see -u option. If you still insist that you want to run pen as root with a control port, use &quot;-u root&quot;.</dd> 
<dt>-F <i>cfgfile</i></dt> 
<dd>Names a configuration file with commands in penctl format (see penctl.1). The file is read after processing all command line arguments, and also after receiving a HUP signal.</dd> 
<dt>-H</dt> 
<dd>Adds X-Forwarded-For header to http requests.</dd> 
<dt>-U</dt> 
<dd>Use udp protocol support</dd> 
<dt>-O command</dt> 
<dd>Allows most penctl commands to be used on the Pen command line.</dd> 
<dt>-P</dt> 
<dd>Use poll() for event notification.</dd> 
<dt>-W</dt> 
<dd>Use weight for server selection.</dd> 
<dt>-X</dt> 
<dd>Adds an exit command to the control interface.</dd> 
<dt>-a</dt> 
<dd>Used in conjunction with -dd to get communication dumps in ascii rather than hexadecimal format.</dd> 
<dt>-b <i>sec</i></dt> 
<dd>Servers that do not respond are blacklisted, i.e. excluded from the server selection algorithm, for the specified number of seconds (default 30).</dd> 
<dt>-T <i>sec</i></dt> 
<dd>Clients are tracked for the specified number of seconds so they can be sent to the same server as the last time (default 0 = never expire clients).</dd> 
<dt>-c <i>N</i></dt> 
<dd>Max number of clients (default 2048).</dd> 
<dt>-d</dt> 
<dd>Debugging (repeat -d for more). The output goes to stderr if we are running in the foreground (see -f) and to syslog (facility user, priority debug) otherwise.</dd> 
<dt>-e <i>host:port</i></dt> 
<dd>host:port specifies the emergency server to contact if all regular servers become unavailable.</dd> 
<dt>-f</dt> 
<dd>Stay in foreground.</dd> 
<dt>-h</dt> 
<dd>Use a hash on the client IP address for the initial server selection. This makes it more predictable where clients will be connected.</dd> 
<dt>-i <i>service_name</i></dt> 
<dd>Windows only. Install pen as a service.</dd> 
<dt>-j <i>dir</i></dt> 
<dd>Run in a chroot environment.</dd> 
<dt>-l <i>file</i></dt> 
<dd>Turn on logging.</dd> 
<dt>-m <i>multi_accept</i></dt> 
<dd>Accept up to <i>multi_accept</i> incoming connections at a time.</dd> 
<dt>-p <i>file</i></dt> 
<dd>Write the pid of the running daemon to <i>file</i>.</dd> 
<dt>-q <i>backlog</i></dt> 
<dd>Allow the queue of pending incoming connections to grow up to a maximum of <i>backlog</i> entries.</dd> 
<dt>-r</dt> 
<dd>Go straight into round-robin server selection without looking up which server a client used the last time.</dd> 
<dt>-s</dt> 
<dd>Stubborn server selection: if the initial choice is unavailable, the client connection is closed without trying another server.</dd> 
<dt>-t <i>sec</i></dt> 
<dd>Connect timeout in seconds (default 5).</dd> 
<dt>-u <i>user</i></dt> 
<dd>Posix only. Run as a different user.</dd> 
<dt>-u <i>service_name</i></dt> 
<dd>Windows only. Uninstall the service.</dd> 
<dt>-x <i>N</i></dt> 
<dd>Max number of simultaneous connections (default 500).</dd> 
<dt>-w <i>file</i></dt> 
<dd>File for status reports in HTML format.</dd> 
<dt>-o <i>option</i></dt> 
<dd>Use option in penctl format.</dd> 
<dt>-E <i>certfile</i></dt> 
<dd>Use the given certificate in PEM format.</dd> 
<dt>-K <i>keyfile</i></dt> 
<dd>Use the given key in PEM format (may be contained in cert).</dd> 
<dt>-G <i>cacertfile</i></dt> 
<dd>File containing the CA's certificate.</dd> 
<dt>-A <i>cacertdir</i></dt> 
<dd>Directory containing CA certificates in hashed format.</dd> 
<dt>-Z</dt> 
<dd>Use SSL compatibility mode.</dd> 
<dt>-R</dt> 
<dd>Require valid peer certificate.</dd> 
<dt>-L <i>protocol</i></dt> 
<dd>ssl23 (default), ssl3 or tls1.</dd> 
<dt>[host:]port OR /path/to/socket</dt> 
<dd>The local address and port pen listens to. By default pen listens to all local addresses. Pen can also use a Unix domain socket as the local listening address.</dd> 
<dt>h1:p1:soft:hard:weight:prio</dt> 
<dd>The address, port and maximum number of simultaneous connections for a remote server. By default, the port is the same as the local port, and the soft limit on the number of connections is unlimited. The hard limit is used for clients which have accessed the server before. The weight and prio are used for the weight- and priority-based server selection algorithms.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Pen runs in a single process, and opens two sockets for each connection. Depending on kernel configuration, pen can run out of file descriptors.</p>
<p>SSL support is available if pen was built with the --with-ssl option.</p>
<p>GeoIP support is available if pen was built with the --with-geoip option.</p>
 <h2>SEE ALSO</h2>
<p>penctl(1), dwatch(1), mergelogs(1), webresolve(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2001-2016 Ulric Eriksson, &lt;ulric@siag.nu&gt;.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>In part inspired by balance by Thomas Obermair.</p>
