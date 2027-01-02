---
title: "qpsmtpd-forkserver(8)"
name: "qpsmtpd-forkserver"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qpsmtpd-forkserver/"
description: "qpsmtpd-forkserver – Fork-on-demand server for qpsmtpd"
---

<p>qpsmtpd-forkserver – Fork-on-demand server for qpsmtpd</p>
 <h2>SYNOPSIS</h2>
<pre><code>qpsmtpd-forkserver [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>qpsmtpd-forkserver</b> is the qpsmtpd frontend script which binds to the SMTP TCP socket and forks as clients connect.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--port <i>port</i>, -p <i>port</i></b></dt> 
<dd>Binds to a specific <i>port</i>, instead of the default 2525.  </dd> 
<dt><b>--user <i>user</i>, -u <i>user</i></b></dt> 
<dd>On startup, switch to run as <i>user</i> instead of the starting user. Applies only when started as root (as is normal when listening on port 25).  </dd> 
<dt><b>--limit-connections <i>limit</i>, -c <i>limit</i></b></dt> 
<dd>Accept at most <i>limit</i> simultaneous connections. Inbound connections beyondthis limit will be deferred or refused.  </dd> 
<dt><b>--max-from-ip <i>limit</i>, -m <i>limit</i></b></dt> 
<dd>Accept at most <i>limit</i> simultaneous connections from any given IP address; does not override <b>--limit-connections</b>, if set.  </dd> 
<dt><b>--listen-address <i>addr</i>, -l <i>addr</i></b></dt> 
<dd>Bind to the local address <i>addr</i>, instead of the default behavior of binding to all interfaces. Can be specified multiple times to bind to more than one interface or local address.  </dd> 
<dt><b>--detach, -d</b></dt> 
<dd>Detach from the controlling terminal at startup, to run as a standalone daemon. See also <b>--pid-file</b>.  </dd> 
<dt><b>--pid-file <i>filename</i></b></dt> 
<dd>Upon startup, and after daemonizing if applicable, write the process ID to <i>filename</i>, for use by sysvinit control scripts or similar utilities.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Ask Bjorn Hansen &lt;ask@develooper.com&gt; <br/> http://smtpd.develooper.com/</p>
