---
title: "mstp_restart(8)"
name: "mstp_restart"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mstp_restart/"
description: "mstp_restart – restart mstpd and reconfigure all attached bridges"
---

<p><code>mstp_restart</code> – restart mstpd and reconfigure all attached bridges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mstp_restart</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mstp_restart</code> is a convenience wrapper around bridge-stp(8). It is installed as a symbolic link to /usr/sbin/bridge-stp; when invoked under this name, the helper script takes the <code>restart</code> action.</p>
<p>Calling <code>mstp_restart</code> is equivalent to running:</p>
<p><code># bridge-stp restart</code></p>
<p>The script:</p>
<ul> <li>sends <code>SIGTERM</code> to the running mstpd(8), if any;</li> <li>starts a fresh mstpd(8) with the arguments listed in <var>MSTPD_ARGS</var> in /etc/bridge-stp.conf;</li> <li>re-adds every bridge that is currently in user_stp mode and is listed in <var>MSTP_BRIDGES</var>, running the per-bridge configuration command (usually /usr/lib/mstpctl-utils/mstp_config_bridge) on each.</li>
</ul>
<p>Bridges that are not in user_stp mode (/sys/class/net/<var>bridge</var>/bridge/stp_state != <code>2</code>) are skipped, with a hint on how to re-enable user-space STP for them.</p>
<p><code>mstp_restart</code> must be run as root. To reconfigure existing bridges without restarting the daemon, use <code>bridge-stp restart_config</code> instead.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/sbin/mstp_restart</dt> 
<dd>Symbolic link to /usr/sbin/bridge-stp.</dd> 
<dt>/etc/bridge-stp.conf</dt> 
<dd>Configuration file read by the underlying bridge-stp(8) script.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Inherits the exit status of bridge-stp(8).</p> <h2>SEE ALSO</h2>
<p>bridge-stp(8), mstpctl(8), mstpd(8)</p> <h2>AUTHORS</h2>
<p><code>mstp_restart</code> ships as part of mstpd(8), written by Vitalii Demianets &lt;<a href="mailto:dvitasgs@gmail.com">dvitasgs@gmail.com</a>&gt; and others.</p>
<p>This manual page was written by Nadzeya Hutsko &lt;<a href="mailto:nadzeya@debian.org">nadzeya@debian.org</a>&gt;</p>
