---
title: "tcpserver(1)"
name: "tcpserver"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpserver/"
description: "tcpserver – accepts incoming TCP connections."
---

<p>tcpserver – accepts incoming TCP connections.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpserver [ opts ] host port prog</code></pre><h2>DESCRIPTION</h2>
<p><i>opts</i> is a series of getopt-style options. <i>host</i> is one argument. <i>port</i> is one argument. <i>prog</i> consists of one or more arguments.</p>
<p><b>tcpserver</b> waits for connections from TCP clients. For each connection, it runs <i>prog</i>, with descriptor 0 reading from the network and descriptor 1 writing to the network. It also sets up several environment variables.</p>
<p>The server's address is given by <i>host</i> and <i>port</i>. <i>port</i> may be a name from /etc/services or a number; if it is 0, <b>tcpserver</b> will choose a free TCP port. <i>host</i> may be 0, allowing connections to any local IP address; or a dotted-decimal IP address, allowing connections only to that address; or a host name, allowing connections to the first IP address for that host. Host names are fed through qualification using dns_ip4_qualify.</p>
<p><b>tcpserver</b> exits when it receives SIGTERM.</p> <h2>OPTIONS</h2>
<p><b>General options:</b></p>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet. Do not print error messages.</dd> 
<dt><b>-Q</b></dt> 
<dd>(Default.) Print error messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose. Print error messages and status messages.</dd>
</dl>
<p><b>Connection options:</b></p>
<dl> 
<dt><b>-c <i>n</i></b></dt> 
<dd>Do not handle more than <i>n</i> simultaneous connections. If there are <i>n</i> simultaneous copies of prog running, defer acceptance of a new connection until one copy finishes. <i>n</i> must be a positive integer. Default: 40.</dd> 
<dt><b>-x <i>cdb</i></b></dt> 
<dd>Follow the rules compiled into <i>cdb</i> by <b><a href="/docs/linux/man/1-tcprules/">tcprules</a></b>(1). These rules may specify setting environment variables or rejecting connections from bad sources. You can rerun <b><a href="/docs/linux/man/1-tcprules/">tcprules</a></b>(1) to change the rules while <b>tcpserver</b> is running.</dd> 
<dt><b>-X</b></dt> 
<dd>With <b>-x <i>cdb,</i></b> <i>allow connections even if</i> <i>cdb</i> does not exist. Normally <b>tcpserver</b> will drop the connection if <i>cdb</i> does not exist.</dd> 
<dt><b>-B <i>banner</i></b></dt> 
<dd>Write <i>banner</i> to the network immediately after each connection is made. <b>tcpserver</b> writes <i>banner</i> before looking up $TCPREMOTEHOST, before looking up $TCPREMOTEINFO, and before checking <i>cdb</i>. This feature can be used to reduce latency in protocols where the client waits for a greeting from the server.</dd> 
<dt><b>-g <i>gid</i></b></dt> 
<dd>Switch group ID to <i>gid</i> after preparing to receive connections. <i>gid</i> must be a positive integer.</dd> 
<dt><b>-u <i>uid</i></b></dt> 
<dd>Switch user ID to <i>uid</i> after preparing to receive connections. <i>uid</i> must be a positive integer.</dd> 
<dt><b>-U</b></dt> 
<dd>Same as <b>-g</b> $GID <b>-u</b> $UID. Typically $GID and $UID are set by <b>envuidgid</b>(8).</dd> 
<dt><b>-1</b></dt> 
<dd>After preparing to receive connections, print the local port number to standard output.</dd> 
<dt><b>-b <i>n</i></b></dt> 
<dd>Allow a backlog of approximately <i>n</i> TCP SYNs. On some systems, <i>n</i> is silently limited to 5. On systems supporting SYN cookies, the backlog is irrelevant.</dd> 
<dt><b>-o</b></dt> 
<dd>Leave IP options alone. If the client is sending packets along an IP source route, send packets back along the same route.</dd> 
<dt><b>-O</b></dt> 
<dd>(Default.) Kill IP options. A client can still use source routing to connect and to send data, but packets will be sent back along the default route.</dd> 
<dt><b>-d</b></dt> 
<dd>Delay sending data for a fraction of a second whenever the remote host is responding slowly. This is currently the default, but it may not be in the future; if you want it, set it explicitly.</dd> 
<dt><b>-D</b></dt> 
<dd>Never delay sending data; enable TCP_NODELAY.</dd>
</dl>
<p><b>Data-gathering options:</b></p>
<dl> 
<dt><b>-h</b></dt> 
<dd>(Default.) Look up the remote host name in DNS to set the environment variable $TCPREMOTEHOST.</dd> 
<dt><b>-H</b></dt> 
<dd>Do not look up the remote host name in DNS; remove the environment variable $TCPREMOTEHOST. To avoid loops, you must use this option for servers on TCP port 53.</dd> 
<dt><b>-p</b></dt> 
<dd>Paranoid. After looking up the remote host name in DNS, look up the IP addresses in DNS for that host name, and remove the environment variable $TCPREMOTEHOST if none of the addresses match the client's IP address.</dd> 
<dt><b>-P</b></dt> 
<dd>(Default.) Not paranoid.</dd> 
<dt><b>-l <i>localname</i></b></dt> 
<dd>Do not look up the local host name in DNS; use <i>localname</i> for the environment variable $TCPLOCALHOST. A common choice for <i>localname</i> is 0. To avoid loops, you must use this option for servers on TCP port 53.</dd> 
<dt><b>-r</b></dt> 
<dd>(Default.) Attempt to obtain $TCPREMOTEINFO from the remote host.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not attempt to obtain $TCPREMOTEINFO from the remote host. To avoid loops, you must use this option for servers on TCP ports 53 and 113.</dd> 
<dt><b>-t <i>n</i></b></dt> 
<dd>Give up on the $TCPREMOTEINFO connection attempt after <i>n</i> seconds. Default: 26.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), argv0(1), fixcrio(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
