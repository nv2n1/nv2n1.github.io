---
title: "tincd(8)"
name: "tincd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tincd/"
description: "tincd – tinc VPN daemon"
---

<p><code>tincd</code> – tinc VPN daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tincd</code></td> <td>[<code>-cdDkKnoLRU</code>] [<code>--config</code>=<var>DIR</var>] [<code>--no-detach</code>] [<code>--debug</code>[=<var>LEVEL</var>]] [<code>--kill</code>[=<var>SIGNAL</var>]] [<code>--net</code>=<var>NETNAME</var>] [<code>--generate-keys</code>[=<var>BITS</var>]] [<code>--option</code>=<var>[HOST.]KEY=VALUE</var>] [<code>--mlock</code>] [<code>--logfile</code>[=<var>FILE</var>]] [<code>--pidfile</code>=<var>FILE</var>] [<code>--bypass-security</code>] [<code>--chroot</code>] [<code>--user</code>=<var>USER</var>] [<code>--help</code>] [<code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is the daemon of tinc, a secure virtual private network (VPN) project. When started, <code>tincd</code> will read it's configuration file to determine what virtual subnets it has to serve and to what other tinc daemons it should connect. It will connect to the ethertap or tun/tap device and set up a socket for incoming connections. Optionally a script will be executed to further configure the virtual device. If that succeeds, it will detach from the controlling terminal and continue in the background, accepting and setting up connections to other tinc daemons that are part of the virtual private network. Under Windows (not Cygwin) tinc will install itself as a service, which will be restarted automatically after reboots.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c,</code> <code>--config</code>=<var>DIR</var></dt> 
<dd>Read configuration files from <var>DIR</var> instead of /etc/tinc/.</dd> 
<dt><code>-D,</code> <code>--no-detach</code></dt> 
<dd>Don't fork and detach. This will also disable the automatic restart mechanism for fatal errors. If not mentioned otherwise, this will show log messages on the standard error output.</dd> 
<dt><code>-d,</code> <code>--debug</code>[=<var>LEVEL</var>]</dt> 
<dd>Increase debug level or set it to <var>LEVEL</var> (see below).</dd> 
<dt><code>-k,</code> <code>--kill</code>[=<var>SIGNAL</var>]</dt> 
<dd>Attempt to kill a running <code>tincd</code> (optionally with the specified <var>SIGNAL</var> instead of SIGTERM) and exit. Under Windows (not Cygwin) the optional argument is ignored, the service will always be stopped and removed.</dd> 
<dt><code>-n,</code> <code>--net</code>=<var>NETNAME</var></dt> 
<dd>Connect to net <var>NETNAME</var>. This will let tinc read all configuration files from /etc/tinc/ <var>NETNAME</var>. Specifying . for <var>NETNAME</var> is the same as not specifying any <var>NETNAME</var>.</dd> 
<dt><code>-K,</code> <code>--generate-keys</code>[=<var>BITS</var>]</dt> 
<dd>Generate public/private RSA keypair and exit. If <var>BITS</var> is omitted, the default length will be 2048 bits. When saving keys to existing files, tinc will not delete the old keys, you have to remove them manually.</dd> 
<dt><code>-o,</code> <code>--option</code>=<var>[HOST.]KEY=VALUE</var></dt> 
<dd>Without specifying a <var>HOST</var>, this will set server configuration variable <var>KEY</var> to <var>VALUE</var>. If specified as <var>HOST.KEY=VALUE</var>, this will set the host configuration variable <var>KEY</var> of the host named <var>HOST</var> to <var>VALUE</var>. This option can be used more than once to specify multiple configuration variables.</dd> 
<dt><code>-L,</code> <code>--mlock</code></dt> 
<dd>Lock tinc into main memory. This will prevent sensitive data like shared private keys to be written to the system swap files/partitions.</dd> 
<dt><code>--logfile</code>[=<var>FILE</var>]</dt> 
<dd>Write log entries to a file instead of to the system logging facility. If <var>FILE</var> is omitted, the default is /var/log/tinc.<var>NETNAME</var>.log.</dd> 
<dt><code>--pidfile</code>=<var>FILE</var></dt> 
<dd>Write PID to <var>FILE</var> instead of /run/tinc.<var>NETNAME</var>.pid. Under Windows this option will be ignored.</dd> 
<dt><code>--bypass-security</code></dt> 
<dd>Disables encryption and authentication of the meta protocol. Only useful for debugging.</dd> 
<dt><code>-R,</code> <code>--chroot</code></dt> 
<dd>With this option tinc chroots into the directory where network config is located (/etc/tinc/NETNAME if -n option is used, or to the directory specified with -c option) after initialization.</dd> 
<dt><code>-U,</code> <code>--user</code>=<var>USER</var></dt> 
<dd>setuid to the specified <var>USER</var> after initialization.</dd> 
<dt><code>--help</code></dt> 
<dd>Display short list of options.</dd> 
<dt><code>--version</code></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>ALRM</dt> 
<dd>Forces <code>tincd</code> to try to connect to all uplinks immediately. Usually <code>tincd</code> attempts to do this itself, but increases the time it waits between the attempts each time it failed, and if <code>tincd</code> didn't succeed to connect to an uplink the first time after it started, it defaults to the maximum time of 15 minutes.</dd> 
<dt>HUP</dt> 
<dd>Partially rereads configuration files. Connections to hosts whose host config file are removed are closed. New outgoing connections specified in tinc.conf will be made. If the <code>--logfile</code> option is used, this will also close and reopen the log file, useful when log rotation is used.</dd> 
<dt>INT</dt> 
<dd>Temporarily increases debug level to 5. Send this signal again to revert to the original level.</dd> 
<dt>USR1</dt> 
<dd>Dumps the connection list to syslog.</dd> 
<dt>USR2</dt> 
<dd>Dumps virtual network device statistics, all known nodes, edges and subnets to syslog.</dd> 
<dt>WINCH</dt> 
<dd>Purges all information remembered about unreachable nodes.</dd>
</dl> <h2>DEBUG LEVELS</h2>
<p>The tinc daemon can send a lot of messages to the syslog. The higher the debug level, the more messages it will log. Each level inherits all messages of the previous level:</p>
<dl> 
<dt>0</dt> 
<dd>This will log a message indicating <code>tincd</code> has started along with a version number. It will also log any serious error.</dd> 
<dt>1</dt> 
<dd>This will log all connections that are made with other tinc daemons.</dd> 
<dt>2</dt> 
<dd>This will log status and error messages from scripts and other tinc daemons.</dd> 
<dt>3</dt> 
<dd>This will log all requests that are exchanged with other tinc daemons. These include authentication, key exchange and connection list updates.</dd> 
<dt>4</dt> 
<dd>This will log a copy of everything received on the meta socket.</dd> 
<dt>5</dt> 
<dd>This will log all network traffic over the virtual private network.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tinc/</dt> 
<dd>Directory containing the configuration files tinc uses. For more information, see <a href="/docs/linux/man/5-tinc-conf/">tinc.conf</a>(5).</dd> 
<dt>/run/tinc.<var>NETNAME</var>.pid</dt> 
<dd>The PID of the currently running <code>tincd</code> is stored in this file.</dd>
</dl> <h2>BUGS</h2>
<p>The <var>BindToInterface</var> option may not work correctly.</p>
<p><b>The cryptography in tinc is not well tested yet. Use it at your own risk!</b></p>
<p>If you find any bugs, report them to tinc@tinc-vpn.org.</p> <h2>TODO</h2>
<p>A lot, especially security auditing.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-tinc-conf/">tinc.conf</a>(5), https://www.tinc-vpn.org/, http://www.cabal.org/.</p>
<p>The full documentation for tinc is maintained as a Texinfo manual. If the info and tinc programs are properly installed at your site, the command <code>info tinc</code> should give you access to the complete manual.</p>
<p>tinc comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to redistribute it under certain conditions; see the file COPYING for details.</p> <h2>AUTHORS</h2>
<p>Ivo Timmermans <br/> Guus Sliepen ⟨guus@tinc-vpn.org⟩</p>
<p>And thanks to many others for their contributions to tinc!</p>
