---
title: "nsd(8)"
name: "nsd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsd/"
description: "nsd – Name Server Daemon (NSD) version 4.15.0."
---

<p><b>nsd</b> - Name Server Daemon (NSD) version 4.15.0.</p> <h2>SYNOPSIS</h2>
<pre><code>nsd [-4] [-6] [-a ip-address[@port]] [-c configfile] [-d] [-h] [-i identity] [-I nsid] [-l logfile] [-N server-count] [-n noncurrent-tcp-count] [-P pidfile] [-p port] [-s seconds] [-t chrootdir] [-u username] [-V level] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>NSD</b> is a complete implementation of an authoritative DNS nameserver. Upon startup, <b>NSD</b> will read the configuration file and put itself into the background and answers queries on port 53 or a different port specified with <b>-p</b> <i>port</i> option. By default, <b>NSD</b> will bind to all local interfaces available. Use the <b>-a</b> <i>ip-address[@port]</i> option to specify a single particular interface address to be bound. If this option is given more than once, <b>NSD</b> will bind its UDP and TCP sockets to all the specified ip-addresses separately. If IPv6 is enabled when <b>NSD</b> is compiled an IPv6 address can also be specified.</p> <h2>OPTIONS</h2>
<p>All the options can be specified in the configfile ( <b>-c</b> argument), except for the <b>-v</b> and <b>-h</b> options. If options are specified on the commandline, the options on the commandline take precedence over the options in the configfile.</p>
<p>Normally <b>NSD</b> should be started with the `<a href="/docs/linux/man/8-nsd-control/">nsd-control</a>(8) start` command invoked from a <i>/etc/rc.d/nsd.sh</i> script or similar at the operating system startup.</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Only listen to IPv4 connections.</dd> 
<dt><b>-6</b></dt> 
<dd>Only listen to IPv6 connections.</dd> 
<dt><b>-a<i> ip-address[@port]</i></b></dt> 
<dd>Listen to the specified <i>ip-address</i>. The <i>ip-address</i> must be specified in numeric format (using the standard IPv4 or IPv6 notation). Optionally, a port number can be given. This flag can be specified multiple times to listen to multiple IP addresses. If this flag is not specified, <b>NSD</b> listens to the wildcard interface.</dd> 
<dt><b>-c<i> configfile</i></b></dt> 
<dd>Read specified <i>configfile</i> instead of the default <i>/etc/nsd/nsd.conf</i>. For format description see <a href="/docs/linux/man/5-nsd-conf/">nsd.conf</a>(5).</dd> 
<dt><b>-d</b></dt> 
<dd>Do not fork, stay in the foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>-i<i> identity</i></b></dt> 
<dd>Return the specified <i>identity</i> when asked for <i>CH TXT ID.SERVER</i> (This option is used to determine which server is answering the queries when they are anycast). The default is the name returned by <a href="/docs/linux/man/3-gethostname/">gethostname</a>(3).</dd> 
<dt><b>-I<i> nsid</i></b></dt> 
<dd>Add the specified <i>nsid</i> to the EDNS section of the answer when queried with an NSID EDNS enabled packet. As a sequence of hex characters or with ascii_ prefix and then an ascii string.</dd> 
<dt><b>-l<i> logfile</i></b></dt> 
<dd>Log messages to the specified <i>logfile</i>. The default is to log to stderr and syslog. If a <b>zonesdir:</b> is specified in the config file this path can be relative to that directory.</dd> 
<dt><b>-N<i> count</i></b></dt> 
<dd>Start <i>count</i> <b>NSD</b> servers. The default is 1. Starting more than a single server is only useful on machines with multiple CPUs and/or network adapters.</dd> 
<dt><b>-n<i> number</i></b></dt> 
<dd>The maximum <i>number</i> of concurrent TCP connection that can be handled by each server. The default is 100.</dd> 
<dt><b>-P<i> pidfile</i></b></dt> 
<dd>Use the specified <i>pidfile</i> instead of the platform specific default, which is mostly <i>/run/nsd/nsd.pid</i>. If a <b>zonesdir:</b> is specified in the config file, this path can be relative to that directory.</dd> 
<dt><b>-p<i> port</i></b></dt> 
<dd>Answer the queries on the specified <i>port</i>. Normally this is port 53.</dd> 
<dt><b>-s<i> seconds</i></b></dt> 
<dd>Produce statistics dump every <i>seconds</i> seconds. This is equal to sending <i>SIGUSR1</i> to the daemon periodically.</dd> 
<dt><b>-t<i> chroot</i></b></dt> 
<dd>Specifies a directory to <i>chroot</i> to upon startup. This option requires you to ensure that appropriate syslogd(8) socket (e.g. <i>chrootdir</i> /dev/log) is available, otherwise <b>NSD</b> won't produce any log output.</dd> 
<dt><b>-u<i> username</i></b></dt> 
<dd>Drop user and group privileges to those of <i>username</i> after binding the socket. The <i>username</i> must be one of: username, id, or id.gid. For example: nsd, 80, or 80.80.</dd> 
<dt><b>-V<i> level</i></b></dt> 
<dd>This value specifies the verbosity level for (non-debug) logging. Default is 0.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number of <b>NSD</b> to standard error and exit.</dd>
</dl>
<p><b>NSD</b> reacts to the following signals:</p>
<dl> 
<dt>SIGTERM</dt> 
<dd>Stop answering queries, shutdown, and exit normally.</dd> 
<dt>SIGHUP</dt> 
<dd>Reopen logfile (assists rotation) and optionally update TSIG keys and zones.</dd> 
<dt>SIGUSR1</dt> 
<dd>Dump BIND8-style statistics into the log. Ignored otherwise.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/run/nsd/nsd.pid</dt> 
<dd>the process id of the name server.</dd> 
<dt>/etc/nsd/nsd.conf</dt> 
<dd>default <b>NSD</b> configuration file</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>NSD</b> will log all the problems via the standard syslog(8) <i>daemon</i> facility, unless the <b>-d</b> option is specified.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-nsd-conf/">nsd.conf</a></i>(5), <i><a href="/docs/linux/man/8-nsd-checkconf/">nsd-checkconf</a></i>(8), <i><a href="/docs/linux/man/8-nsd-control/">nsd-control</a></i>(8)</p> <h2>AUTHORS</h2>
<p><b>NSD</b> was written by NLnet Labs and RIPE NCC joint team. Please see CREDITS file in the distribution for further details.</p>
