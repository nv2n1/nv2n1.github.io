---
title: "tcpsvd(8)"
name: "tcpsvd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpsvd/"
description: "tcpsvd – TCP/IP service daemon"
---

<p>tcpsvd – TCP/IP service daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tcpsvd [-hpEvv] [-c n] [-C n:msg] [-b n] [-u user] [-l name] [-i dir|-x cdb] [ -t sec] host port prog</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpsvd</b> creates a TCP/IP socket, binds it to the address <i>host</i>:<i>port</i>, and listens on the socket for incoming connections.</p>
<p>On each incoming connection, <b>tcpsvd</b> conditionally runs a program, with standard input reading from the socket, and standard output writing to the socket, to handle this connection. <b>tcpsvd</b> keeps listening on the socket for new connections, and can handle multiple connections simultaneously.</p>
<p><b>tcpsvd</b> optionally checks for special instructions depending on the IP address or hostname of the client that initiated the connection, see <b>ipsvd-instruct</b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>host</i></dt> 
<dd><i>host</i> either is a hostname, or a dotted-decimal IP address, or 0. If <i>host</i> is 0, <b>tcpsvd</b> accepts connections to any local IP address.</dd> 
<dt><i>port</i></dt> 
<dd><b>tcpsvd</b> accepts connections to <i>host</i>:<i>port</i>. <i>port</i> may be a name from /etc/services or a number.</dd> 
<dt><i>prog</i></dt> 
<dd><i>prog</i> consists of one or more arguments. For each connection, <b>tcpsvd</b> normally runs <i>prog</i>, with file descriptor 0 reading from the network, and file descriptor 1 writing to the network. By default it also sets up TCP-related environment variables, see <b>tcp-environ</b>(5)</dd> 
<dt><b>-i <i>dir</i></b></dt> 
<dd>read instructions for handling new connections from the instructions directory <i>dir</i>. See <b>ipsvd-instruct</b>(5) for details.</dd> 
<dt><b>-x <i>cdb</i></b></dt> 
<dd>read instructions for handling new connections from the constant database <i>cdb</i>. The constant database normally is created from an instructions directory by running <b>ipsvd-cdb</b>(8).</dd> 
<dt><b>-t <i>sec</i></b></dt> 
<dd>timeout. This option only takes effect if the -i option is given. While checking the instructions directory, check the time of last access of the file that matches the clients address or hostname if any, discard and remove the file if it wasn't accessed within the last <i>sec</i> seconds; <b>tcpsvd</b> does not discard or remove a file if the user's write permission is not set, for those files the timeout is disabled. Default is 0, which means that the timeout is disabled.</dd> 
<dt><b>-l <i>name</i></b></dt> 
<dd>local hostname. Do not look up the local hostname in DNS, but use <i>name</i> as hostname. This option must be set if <b>tcpsvd</b> listens on port 53 to avoid loops.</dd> 
<dt><b>-u <i>[:]user[:group]</i></b></dt> 
<dd>drop permissions. Set uid and gid to the <i>user</i>'s uid and gid, as found in <i>/etc/passwd</i>, before running <i>prog</i>. If <i>user</i> is followed by a colon and a <i>group</i>, set the gid to <i>group</i>'s gid, as found in <i>/etc/group</i>, instead of <i>user</i>'s gid. If <i>group</i> consists of a colon-separated list of group names, set the group ids of all listed groups. If <i>user</i> is prefixed with a colon, the <i>user</i> and all <i>group</i> arguments are interpreted as uid and gids respectively, and not looked up in the password or group file. All supplementary groups are removed.</dd> 
<dt><b>-c <i>n</i></b></dt> 
<dd>concurrency. Handle up to <i>n</i> connections simultaneously. Default is 30. If there are <i>n</i> connections active, <b>tcpsvd</b> defers acceptance of a new connection until an active connection is closed.</dd> 
<dt><b>-C <i>n</i>[:<i>msg</i>]</b></dt> 
<dd>per host concurrency. Allow only up to <i>n</i> connections from the same IP address simultaneously. If there are <i>n</i> active connections from one IP address, new incoming connections from this IP address are closed immediately. If <i>n</i> is followed by :<i>msg,</i> the message <i>msg</i> is written to the client if possible, before closing the connection. By default <i>msg</i> is empty. See <b>ipsvd-instruct</b>(5) for supported escape sequences in <i>msg</i>. <p>For each accepted connection, the current per host concurrency is available through the environment variable <i>TCPCONCURRENCY</i>. <i>n</i> and <i>msg</i> can be overwritten by <b>ipsvd</b>(7) instructions, see <b>ipsvd-instruct</b>(5). By default <b>tcpsvd</b> doesn't keep track of connections.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Look up the client's hostname in DNS.</dd> 
<dt><b>-p</b></dt> 
<dd>paranoid. After looking up the client's hostname in DNS, look up the IP addresses in DNS for that hostname, and forget about the hostname if none of the addresses match the client's IP address. You should set this option if you use hostname based instructions. The -p option implies the -h option.</dd> 
<dt><b>-b <i>n</i></b></dt> 
<dd>backlog. Allow a backlog of approximately <i>n</i> TCP SYNs. On some systems <i>n</i> is silently limited. Default is 20.</dd> 
<dt><b>-E</b></dt> 
<dd>no special environment. Do not set up TCP-related environment variables.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose messsages to standard output.</dd> 
<dt><b>-vv</b></dt> 
<dd>more verbose. Print more verbose messages to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ipsvd(7), sslsvd(8), udpsvd(8), ipsvd-instruct(5), ipsvd-cdb(8), sslio(8)</p>
<p>http://smarden.org/ipsvd/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
