---
title: "diod(8)"
name: "diod"
section: "8"
letter: "d"
url: "/docs/linux/man/8-diod/"
description: "diod – distributed I/O daemon"
---

<p>diod – distributed I/O daemon</p> <h2>SYNOPSIS</h2>
<pre><code>diod [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>diod</b> is the distributed I/O daemon server, which implements I/O forwarding on Linux clusters.</p>
<p>Configuration is read from the diod.conf (5) config file. Some configuration can be overridden on the command line, as described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-f, --foreground</i></dt> 
<dd>Do not change working directory to /var/run, drop the controlling terminal, or run in the background. Send logs to stderr not syslog, unless sent somewhere else by <i>-L</i>.</dd> 
<dt><i>-r, --rfdno INT</i></dt> 
 
<dt><i>-w, --wfdno INT</i></dt> 
<dd>Serve a connected client inherited on the specified read and write file descriptors. For file descriptors connected bidirectionally, the two options may be set to the same value.</dd> 
<dt><i>-l, --listen address</i></dt> 
<dd>Set the listen address. The address may be in the form of HOST:PORT, IP:PORT, or /path/to/unix_domain_socket form (default 0.0.0.0:564). This option may be specified more than once. It overrides the <i>listen</i> config file setting.</dd> 
<dt><i>-t, --nwthreads INT</i></dt> 
<dd>Set the number of worker threads to spawn to handle 9P operations for each unique aname. This option overrides the <i>nwthreads</i> setting in diod.conf (5). The default is 16.</dd> 
<dt><i>-e, --export PATH</i></dt> 
<dd>Set the file system to be exported. This option may be specified more than once. It overrides the <i>exports</i> setting in diod.conf (5).</dd> 
<dt><i>-E, --export-all</i></dt> 
<dd>Export everything in the server's /proc/mounts.</dd> 
<dt><i>-o, --export-opts OPT[,OPT,...]</i></dt> 
<dd>Set global export options. This option overrides the <i>exportopts</i> setting in diod.conf (5).</dd> 
<dt><i>-n, --no-auth</i></dt> 
<dd>This option allows users to attach without security credentials. It overrides the <i>auth_required</i> setting in diod.conf (5).</dd> 
<dt><i>-N, --no-userdb</i></dt> 
<dd>This option disables password/group lookups. It allows any uid to attach and assumes gid=uid, and supplementary groups contain only the primary gid. It overrides the <i>userdb</i> setting in diod.conf (5).</dd> 
<dt><i>-S, --allsquash</i></dt> 
<dd>Remap all users to the squash user. The attaching user need not be present in the server's password file. This option overrides the <i>allsquash</i> setting in diod.conf (5).</dd> 
<dt><i>-U, --squashuser</i></dt> 
<dd>Set the squash user. The default is nobody. This option overrides the <i>squashuser</i> setting in diod.conf (5). Note: if <b>diod</b> is not run as root, the effective uid overrides the <i>squashuser</i>.</dd> 
<dt><i>-u, --runas-uid UID</i></dt> 
<dd>Run the server as UID and only allow that user to attach. If invoked as root, <b>diod</b> sets real and effective uid, gid, and supplementary groups to those belonging to UID.</dd> 
<dt><i>-L, --logdest DEST</i></dt> 
<dd>Set the destination for logging. Possible destinations are <i>syslog:facility:level</i>, <i>stderr</i>, <i>stdout</i>, or a file name. This option overrides the <i>logdest</i> setting in diod.conf (5).</dd> 
<dt><i>-d, --debug MASK</i></dt> 
<dd>Set the debug mask. The bit values are: <br/> 0x01 - log decoded 9P protocol messages</dd> 
<dt><i>-c, --config-file PATH</i></dt> 
<dd>Set config file path.</dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/diod <br/> /etc/diod.conf</p> <h2>SEE ALSO</h2>
<p>diod.conf (5), mount.diod (8), hosts_access (5)</p>
