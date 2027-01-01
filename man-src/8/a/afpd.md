---
title: "afpd(8)"
name: "afpd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afpd/"
description: "afpd – Apple Filing Protocol daemon"
---

<p>afpd – Apple Filing Protocol daemon</p> <h2>Synopsis</h2>
<p>afpd [-d] [-F configfile]</p><p>afpd [-v | -V | -h]</p><h2>Description</h2>
<p><b>afpd</b> provides an Apple Filing Protocol (AFP) interface to the Unix file system. It is normally started at boot time by <b>netatalk</b>(8).</p>
<p><i>afp.conf</i> is the configuration file used by <b>afpd</b> to determine the behavior and configuration of a file server.</p> <h2>Options</h2>
<p><b>-d</b></p> <p>Do not disassociate daemon from terminal.</p> <p><b>-v</b></p> <p>Print version information and exit.</p> <p><b>-V</b></p> <p>Print verbose information and exit.</p> <p><b>-h</b></p> <p>Print help and exit.</p> <p><b>-F</b> <i>configfile</i></p> <p>Specifies the configuration file to use.</p> <h2>Signals</h2>
<p>To shut down a user’s <b>afpd</b> process it is recommended that <i>SIGKILL (-9)</i> <i>NOT</i> be used, except as a last resort, as this may leave the CNID database in an inconsistent state. The safe way to terminate an <b>afpd</b> is to send it a <i>SIGTERM (-15)</i> signal and wait for it to die on its own.</p>
<p>SIGTERM and SIGUSR1 signals that are sent to the parent <b>afpd</b> process are propagated to the children, so all processes will be affected.</p>
<p>SIGTERM</p> <p>Clean exit. Propagates from parent to children.</p> <p>SIGQUIT</p> <p>Sending this to the parent <b>afpd</b> will cause it to exit, but leaving all children running! This can be used to implement an AFP service without downtime.</p> <p>SIGHUP</p> <p>Sending a <i>SIGHUP</i> to afpd will cause it to reload its configuration files.</p> <p>SIGINT</p> <p>Sending a <i>SIGINT</i> to a child <b>afpd</b> enables <i>max_debug</i> logging and dumps caches to the system tmp directory:</p>
<dl> 
<dt>•</dt> 
<dd>Debug log: <i>afpd.PID.XXXXXX</i></dd> 
<dt>•</dt> 
<dd>Directory cache: <i>dircache.PID</i></dd>
</dl>
<p><b>Directory cache dump</b> (see <b>dircache mode</b> in <b>afp.conf(5)</b>):</p>
<dl> 
<dt>•</dt> 
<dd><b>LRU mode</b>: Single queue of cached entries</dd> 
<dt>•</dt> 
<dd><b>ARC mode</b>: T1/T2 (cached), B1/B2 (ghost) lists, parameter p, statistics</dd>
</dl>
<p>Sending another <i>SIGINT</i> reverts to original log settings.</p> <p>SIGUSR1</p> <p>The <b>afpd</b> process will send the message “The server is going down for maintenance.” to the client and shut itself down in 5 minutes. New connections are not allowed. If this is sent to a child afpd, the other children are not affected. However, the main process will still exit, disabling all new connections.</p> <p>SIGUSR2</p> <p>Send a server message to the AFP client of a child <b>afpd</b> process. When the signal is received, <b>afpd</b> looks in the message directory (default: <i>LOCALSTATEDIR/netatalk/msg/</i>; the compiled-in path is printed by <b>afpd -V</b>) for a message file in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd><i>message.PID</i> — a file whose name ends with the child process ID</dd> 
<dt>2.</dt> 
<dd><i>message</i> — a fallback used when no PID-specific file is found</dd>
</dl>
<p>The contents of the file are read and forwarded to the connected AFP client as a server message. The file is deleted after it is read. This signal must only be sent to a <b>child</b> afpd process. The parent afpd does not install a SIGUSR2 handler, so sending it there will terminate the parent process and prevent new connections.</p>
<p><b>Example usage:</b></p>
<dl> 
 
<dd> <pre># Find the child afpd PID for the connected user, then:
echo &quot;Scheduled maintenance tonight at 22:00&quot; \
    &gt; LOCALSTATEDIR/netatalk/msg/message.PID
kill -USR2 PID
</pre> </dd>
</dl> <h2>Files</h2>
<p><i>afp.conf</i></p> <p>configuration file used by afpd</p> <p><i>extmap.conf</i></p> <p>file name extension mapping</p> <p><i>afp_signature.conf</i></p> <p>list of server signatures</p> <p><i>afp_voluuid.conf</i></p> <p>list of UUIDs for Time Machine volumes</p> <p><i>LOCALSTATEDIR/netatalk/msg/message.PID</i>, <i>LOCALSTATEDIR/netatalk/msg/message</i></p> <p>Server message files read on SIGUSR2. The PID-specific form (<i>message.PID</i>) targets a single connected client; the plain <i>message</i> form is a fallback when no PID-specific file exists. Both are deleted after being read. The compiled-in directory path is printed by <b>afpd -V</b>.</p> <h2>See Also</h2>
<p>netatalk(8), <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5), afp.conf(5), afp_signature.conf(5), afp_voluuid.conf(5), extmap.conf(5), dbd(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
