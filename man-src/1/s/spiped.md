---
title: "spiped(1)"
name: "spiped"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spiped/"
description: "spiped – secure pipe daemon"
---

<p>spiped – secure pipe daemon</p> <h2>SYNOPSIS</h2>
<pre><code>spiped {-e | -d} -s &lt;source socket&gt; -t &lt;target socket&gt; -k &lt;key file&gt;
[-DFj] [-b &lt;bind address&gt;] [-f | -g] [-n &lt;max # connections&gt;]
[-o &lt;connection timeout&gt;] [-p &lt;pidfile&gt;] [-r &lt;rtime&gt; | -R] [--syslog]
[-u &lt;username&gt; | &lt;:groupname&gt; | &lt;username:groupname&gt;]
spiped -v</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Take unencrypted connections from the <i>source socket</i> and send encrypted connections to the <i>target socket</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Take encrypted connections from the <i>source socket</i> and send unencrypted connections to the <i>target socket</i>.</dd> 
<dt><b>-s &lt;source socket&gt;</b></dt> 
<dd>Address on which spiped should listen for incoming connections. The accepted formats are the same as the ones accepted by <i>target socket</i>. Note that contrary to <i>target socket</i> hostnames are resolved when <b>spiped</b> is launched and are not re-resolved later; thus if DNS entries change <b>spiped</b> will continue to accept connections at the expired address.</dd> 
<dt><b>-t &lt;target socket&gt;</b></dt> 
<dd>Address to which <b>spiped</b> should connect. Must be in one of the following formats:</dd>
</dl>
<ul> <li>/absolute/path/to/unix/socket</li> <li>host.name:port</li> <li>[ip.v4.ad.dr]:port</li> <li>[ipv6::addr]:port</li>
</ul>
<dl> 
 
<dd>Hostnames are re-resolved every <i>rtime</i> seconds.</dd>
</dl>
<dl> 
<dt><b>-k &lt;key file&gt;</b></dt> 
<dd>Use the provided key file to authenticate and encrypt. Pass &quot;-&quot; to read from standard input.</dd> 
<dt><b>-b &lt;bind address&gt;</b></dt> 
<dd>Bind the outgoing address. If this is a network address, the port number may either be specified or left to the operating system. If you specify the port number, the operating system will not permit you to open a second connection until the first one has completely expired (i.e. the TCP state is no longer in the TIME-WAIT state).</dd> 
<dt><b>-D</b></dt> 
<dd>Wait for DNS. Normally when <b>spiped</b> is launched it resolves addresses and binds to its <i>source socket</i> before the parent process returns; with this option it will daemonize first and retry failed DNS lookups until they succeed. This allows <b>spiped</b> to launch even if DNS isn't set up yet, but at the expense of losing the guarantee that once <b>spiped</b> has finished launching it will be ready to create pipes.</dd> 
<dt><b>-f</b></dt> 
<dd>Use fast/weak handshaking: This reduces the CPU time spent in the initial connection setup by disabling the Diffie-Hellman handshake, at the expense of losing perfect forward secrecy.</dd> 
<dt><b>-g</b></dt> 
<dd>Require perfect forward secrecy by dropping connections if the other host is using the -f option.</dd> 
<dt><b>-F</b></dt> 
<dd>Run in foreground. This can be useful with systems like daemontools.</dd> 
<dt><b>-j</b></dt> 
<dd>Disable transport layer keep-alives. (By default they are enabled.)</dd> 
<dt><b>-n &lt;max # connections&gt;</b></dt> 
<dd>Limit on the number of simultaneous connections allowed. A value of 0 indicates that no limit should be imposed; this may be inadvisable in some circumstances, since <b>spiped</b> will terminate if it fails to allocate memory for handling a new connection. Defaults to 100 connections.</dd> 
<dt><b>-o &lt;connection timeout&gt;</b></dt> 
<dd>Timeout, in seconds, after which an attempt to connect to the target or a protocol handshake will be aborted (and the connection dropped) if not completed. Defaults to 5s.</dd> 
<dt><b>-p &lt;pidfile&gt;</b></dt> 
<dd>File to which <b>spiped</b>'s process ID should be written. Defaults to <i>source socket</i>.pid (in the current directory if <i>source socket</i> is not an absolute path). No file will be written if -F (run in foreground) is used.</dd> 
<dt><b>-r &lt;rtime&gt;</b></dt> 
<dd>Re-resolve the address of <i>target socket</i> every <i>rtime</i> seconds. Defaults to re-resolution every 60 seconds.</dd> 
<dt><b>-R</b></dt> 
<dd>Disable target address re-resolution.</dd> 
<dt><b>--syslog</b></dt> 
<dd>After daemonizing, send warnings to syslog instead of stderr. Has no effect if -F (run in foreground) is used.</dd> 
<dt><b>-u &lt;username&gt; | &lt;:groupname&gt; | &lt;username:groupname&gt;</b></dt> 
<dd>After binding a socket, change the user to <i>username</i> and/or the group to <i>groupname</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version number.</dd>
</dl> <h2>SIGNALS</h2>
<p>spiped provides special treatment of the following signals:</p>
<dl> 
<dt><b>SIGTERM</b></dt> 
<dd>On receipt of the <i>SIGTERM</i> signal <b>spiped</b> will stop accepting new connections and exit once there are no active connections left.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>spipe</b>(1).</p>
