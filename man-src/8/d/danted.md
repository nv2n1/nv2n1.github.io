---
title: "danted(8)"
name: "danted"
section: "8"
letter: "d"
url: "/docs/linux/man/8-danted/"
description: "danted – network proxyserver"
---

<p>danted – network proxyserver</p> <h2>SYNOPSIS</h2>
<pre><code>danted [-DLVdhnv] [-N number] [-f file] [-p file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Dante</b> implements the socks standard and can function as a firewall between networks.</p>
<p><b>Dante</b> relays TCP and UDP both from outside the network and in, and from inside and out.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-D</b></dt> 
<dd><b>Dante</b> will detach from the controlling terminal and run in the background as a system daemon.</dd> 
<dt><b>-L</b></dt> 
<dd>Displays the license <b>Dante</b> comes under.</dd> 
<dt><b>-N</b><i>number</i></dt> 
<dd><b>Dante</b> will fork of <i>number</i> &quot;main servers&quot; when starting. This can be used for servers that are extremely busy, or to provide a (very) poor mans redundancy setup, as Dante will try to make these &quot;main servers&quot; as independent of each others as possible. It is unlikely that setting this number to anything higher than the number of CPUs will improve performance.</dd> 
<dt><b>-V</b></dt> 
<dd>Verifies config file and exits.</dd> 
<dt><b>-d</b><i>number</i></dt> 
<dd>Sets the level of debugging, zero to disable.</dd> 
<dt><b>-f</b><i>file</i></dt> 
<dd><b>Dante</b> will read its configuration from <i>file</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Shows the currently valid options.</dd> 
<dt><b>-n</b></dt> 
<dd>Disables TCP keep-alive messages. Normally <b>Dante</b> enables TCP keep-alive messages so that connections from machines that have crashed or for other reasons no longer can be reached time out. Note that this can take several hours. See also the &quot;timeout&quot; option in danted.conf(5).</dd> 
<dt><b>-p</b><i>file</i></dt> 
<dd><b>Dante</b> will write the pid of the main process to this file. <i>file</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays <b>Dante</b> version.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reload the configuration file. Will also reopen logfiles.</dd> 
<dt><b>SIGINFO/SIGUSR1</b></dt> 
<dd>Print some information about the servers current state and clients.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Use <b>TMPDIR</b> for temporary files. <b>Dante</b> will use this directory for lockfiles and memory-mapped files. It is recommended that <b>TMPDIR</b> be set to a (local) filesystem with low latency. The directory should have read/write/execute permission by both the privileged and unprivileged userid (as specified in /etc/danted.conf), but no other non-privileged users.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/danted.conf</dt> 
<dd><b>Dante</b> server configuration file.</dd>
</dl> <h2>AUTHORS</h2>
<p>For inferno Nettverk A/S: <br/> Michael Shuldman <br/> Karl-Andre' Skevik</p> <h2>SEE ALSO</h2>
<p>dante.conf(5), danted.conf(5)</p>
<p>Information about new releases and other related issues can be found on the <b>Dante</b> WWW home page: http://www.inet.no/dante/</p>
<p>Information about commercial support can be found on the <b>Dante</b> WWW support page: http://www.inet.no/dante/support.html</p>
 <h2>BUGS</h2>
<p>See the accompanying BUGS file. New ones should be reported to dante-bugs@inet.no.</p>
