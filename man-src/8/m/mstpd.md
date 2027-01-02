---
title: "mstpd(8)"
name: "mstpd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mstpd/"
description: "mstpd – Multiple Spanning Tree Protocol daemon"
---

<p><code>mstpd</code> – Multiple Spanning Tree Protocol daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mstpd</code></td> <td>[<code>-d</code>] [<code>-s</code>] [<code>-v</code> <var>level</var>]</td> </tr>
</table><table> <tr> <td><code>mstpd</code></td> <td><code>-V</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mstpd</code> is a user-space daemon that implements the IEEE 802.1D-2004 STP, the IEEE 802.1D-2004 RSTP and the IEEE 802.1Q-2005 MSTP variants of the Spanning Tree Protocol for Linux bridges. It replaces the in-kernel STP implementation by running the bridge in <i>user_stp</i> mode and translates the resulting CIST port states back to the kernel bridge.</p>
<p><code>mstpd</code> relies on the bridge-stp(8) helper script, which the kernel invokes whenever STP is enabled or disabled on a bridge (via <code>brctl stp</code> <var>bridge</var> <code>on</code> / <code>off</code> or <code>ip link set</code> <var>bridge</var> <code>type bridge stp_state</code> <var>0|1</var>), to start, stop and attach bridges to the running daemon. Once started, <code>mstpd</code> is configured at runtime through mstpctl(8).</p>
<p>The MSTP code path is largely untested and is not recommended for production use; the STP and RSTP code paths are well exercised and pass the IXIA ANVL RSTP test suite (with the exception of looped-back BPDUs).</p>
<p>By default, <code>mstpd</code> forks into the background, writes its PID to /var/run/mstpd.pid, and logs through <a href="/docs/linux/man/3-syslog/">syslog</a>(3) under the <code>daemon</code> facility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code></dt> 
<dd>Do not daemonize. <code>mstpd</code> stays in the foreground and logs to standard output instead of <a href="/docs/linux/man/3-syslog/">syslog</a>(3), unless <code>-s</code> is also given. Useful for debugging and for running under a service supervisor.</dd> 
<dt><code>-s</code></dt> 
<dd>Log to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) even when running in the foreground. Implied when daemonizing.</dd> 
<dt><code>-v</code> <var>level</var></dt> 
<dd>Set the log verbosity. <var>level</var> is an integer: <code>0</code> silences all output, <code>1</code> prints errors only, <code>2</code> (the default) adds informational messages, and <code>3</code> adds debug traces. Higher values up to <code>100</code> are accepted but produce no additional detail.</dd> 
<dt><code>-V</code></dt> 
<dd>Print the <code>mstpd</code> version and exit.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><code>SIGTERM</code>, <code>SIGINT</code>, <code>SIGHUP</code>, <code>SIGUSR2</code></dt> 
<dd>Shut down cleanly.</dd> 
<dt><code>SIGUSR1</code></dt> 
<dd>Raise the log level to <code>debug</code> at runtime.</dd> 
<dt><code>SIGPIPE</code></dt> 
<dd>Ignored.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/run/mstpd.pid</dt> 
<dd>PID file written when running as a daemon.</dd> 
<dt>/etc/bridge-stp.conf</dt> 
<dd>Configuration file read by bridge-stp(8); controls whether <code>mstpd</code> is started automatically and which arguments are passed to it.</dd>
</dl>
<p>mstpctl(8) talks to the daemon over a Linux abstract Unix-domain socket (<code>AF_UNIX</code> name <code>\0.mstp_server</code>), not over a socket file in the filesystem.</p> <h2>EXIT STATUS</h2>
<p><code>mstpd</code> exits <code>0</code> on a clean shutdown and non-zero on a fatal error (failure to daemonize, to create the PID file, to open the control socket, or to attach to <a href="/docs/linux/man/7-netlink/">netlink</a>(7)).</p> <h2>EXAMPLES</h2>
<p>Run in the foreground with debug logging, for troubleshooting:</p>
<p><code># mstpd -d -v 4</code></p>
<p>Enable user-space STP on a bridge so that the kernel hands control to <code>mstpd</code> through bridge-stp(8):</p>
<p><code># ip link set br0 type bridge stp_state 1</code></p>
<p>Inspect the running daemon's view of a bridge:</p>
<p><code># mstpctl showbridge br0</code></p> <h2>SEE ALSO</h2>
<p>mstpctl-utils-interfaces(5), <a href="/docs/linux/man/8-brctl/">brctl</a>(8), bridge-stp(8), <a href="/docs/linux/man/8-ip/">ip</a>(8), mstp_restart(8), mstpctl(8)</p> <h2>STANDARDS</h2>
<p><cite>IEEE Std 802.1D-2004, Media Access Control (MAC) Bridges.</cite> <cite>IEEE Std 802.1Q-2005, Virtual Bridged Local Area Networks.</cite></p> <h2>AUTHORS</h2>
<p><code>mstpd</code> was written by Srinivas Aji &lt;<a href="mailto:Aji_Srinivas@emc.com">Aji_Srinivas@emc.com</a>&gt; and Vitalii Demianets &lt;<a href="mailto:dvitasgs@gmail.com">dvitasgs@gmail.com</a>&gt;, with contributions from many others.</p>
<p>This manual page was written by Nadzeya Hutsko &lt;<a href="mailto:nadzeya@debian.org">nadzeya@debian.org</a>&gt;</p>
