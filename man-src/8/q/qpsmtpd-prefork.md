---
title: "qpsmtpd-prefork(8)"
name: "qpsmtpd-prefork"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qpsmtpd-prefork/"
description: "qpsmtpd-prefork – Preforkin server for qpsmtpd"
---

<p>qpsmtpd-prefork – Preforkin server for qpsmtpd</p>
 <h2>SYNOPSIS</h2>
<pre><code>qpsmtpd-prefork [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>qpsmtpd-prefork</b> is the qpsmtpd frontend script which binds to the SMTP TCP socket, and asynchronously forks new children in advance of new connections.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--port <i>port</i></b></dt> 
<dd>Binds to a specific <i>port</i>, instead of the default 2525.  </dd> 
<dt><b>--user <i>user</i></b></dt> 
<dd>On startup, switch to run as <i>user</i> instead of the starting user. Applies only when started as root (as is normal when listening on port 25).  </dd> 
<dt><b>--limit-connections <i>limit</i></b></dt> 
<dd>Accept at most <i>limit</i> simultaneous connections. Inbound connections beyondthis limit will be deferred or refused.  </dd> 
<dt><b>--max-from-ip <i>limit</i></b></dt> 
<dd>Accept at most <i>limit</i> simultaneous connections from any given IP address; does not override <b>--limit-connections</b>, if set.  </dd> 
<dt><b>--children <i>limit</i></b></dt> 
<dd>Limit the total number of child processes to <i>limit</i>; once all children are handling requests, further connections are deferred.  </dd> 
<dt><b>--idle-children <i>count</i></b></dt> 
<dd> <p>Keep <i>count</i> child processes available, subject to the upper bound given via --children. Specify 0 to disable preforking entirely.</p>  </dd> 
<dt><b>--interface <i>addr</i></b></dt> 
<dd>Bind to the local address <i>addr</i>, instead of the default behavior of binding to all interfaces. Can be specified multiple times to bind to more than one interface or local address.  </dd> 
<dt><b>--renice-parent <i>delta</i></b></dt> 
<dd> <p>Adjust the priority of the parent process by <i>delta</i>, yielding more CPU time to other processes. The default is 5.</p>  </dd> 
<dt><b>--detach</b></dt> 
<dd>Detach from the controlling terminal at startup, to run as a standalone daemon. See also <b>--pid-file</b>.  </dd> 
<dt><b>--pid-file <i>filename</i></b></dt> 
<dd>Upon startup, and after daemonizing if applicable, write the process ID to <i>filename</i>, for use by sysvinit control scripts or similar utilities.  </dd> 
<dt><b>--pretty-child</b></dt> 
<dd> <p>Update child process names within the process table.</p>  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the qpsmtpd release version and exit.  </dd> 
<dt><b>--debug</b></dt> 
<dd>Be somewhat more verbose about logging during startup (has no effect once fully started).  </dd> 
<dt><b>--help</b></dt> 
<dd>Display commandline help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2006, SoftScan; based on qpsmtpd-forkserver by Ask Bjorn Hansen &lt;ask@develooper.com&gt;</p>
<p>http://smtpd.develooper.com/</p>
