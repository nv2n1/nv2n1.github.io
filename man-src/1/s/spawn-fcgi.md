---

title: "spawn-fcgi(1)"
name: "spawn-fcgi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spawn-fcgi/"
description: "spawn-fcgi – Spawns FastCGI processes"
---

<p>spawn-fcgi – Spawns FastCGI processes</p> <h2>SYNOPSIS</h2>
<p>spawn-fcgi [options] [ -- &lt;fcgiapp&gt; [fcgi app arguments]]</p><p>spawn-fcgi -v</p><p>spawn-fcgi -h</p><h2>DESCRIPTION</h2>
<p><i>spawn-fcgi</i> is used to spawn remote and local FastCGI processes.</p>
<p>While it is obviously needed to spawn remote FastCGI backends (the web server can only spawn local ones), it is recommended to spawn local backends with spawn-fcgi, too.</p>
<p>Reasons why you may want to use spawn-fcgi instead of something else:</p>
<ul> <li>Privilege separation without needing a suid-binary or running a server as root.</li> <li>You can restart your web server and the FastCGI applications without restarting the others.</li> <li>You can run them in different chroot()s.</li> <li>Running your FastCGI applications doesn't depend on the web server you are running, which allows for easier testing of other web servers.</li>
</ul> <h2>OPTIONS</h2>
<p><i>spawn-fcgi</i> accepts the following options:</p>
<dl> 
<dt><b>-f &lt;path&gt;</b></dt> 
<dd>Filename of the FastCGI application to spawn. This option is deprecated and it is recommend to always specify the application (absolute path) and its parameters after &quot;--&quot;; the fcgiapp parameter is directly used for the exec() call, while for starting the binary given with -f /bin/sh is needed (which may not be available in a chroot).</dd>
<dd>This option is ignored if fcgiapp is given.</dd></dl>
<dl> 
<dt><b>-d &lt;path&gt;</b></dt> 
<dd>Change the current directory before spawning the application.</dd> 
<dt><b>-a &lt;address&gt;</b></dt> 
<dd>IPv4/IPv6 address to bind to; only used if -p is given too. Defaults to &quot;0.0.0.0&quot; (IPv4).</dd> 
<dt><b>-p &lt;port&gt;</b></dt> 
<dd>TCP port to bind to; you cannot combine this with the -s option.</dd> 
<dt><b>-s &lt;path&gt;</b></dt> 
<dd>Path to the Unix domain socket to bind to; you cannot combine this with the -p option.</dd> 
<dt><b>-C &lt;children&gt;</b></dt> 
<dd>(PHP only) Number of children to spawn by setting the PHP_FCGI_CHILDREN environment variable. Default is not to overwrite the environment variable; php will spawn no children if the variable is not set (same as setting it to 0).</dd> 
<dt><b>-F &lt;children&gt;</b></dt> 
<dd>Number of children to fork, defaults to 1. This option doesn't work with -n, have a look at <b>multiwatch(1)</b> if you want to supervise multiple forks on the same socket.</dd> 
<dt><b>-b &lt;backlog&gt;</b></dt> 
<dd>backlog to allow on the socket (default 1024). This is usually limited by the kernel too, check sysctl net.core.somaxconn (default 128) for linux.</dd>
<dd>backlog is the queue of connections that the kernel accepts before the userspace application sees them.</dd></dl>
<dl> 
<dt><b>-P &lt;path&gt;</b></dt> 
<dd>Name of the PID file for spawned processes (ignored in no-fork mode)</dd> 
<dt><b>-n</b></dt> 
<dd>No forking should take place (for daemontools)</dd> 
<dt><b>-M &lt;mode&gt;</b></dt> 
<dd>Change file mode of the Unix domain socket (octal integer); only used if -s is given too. Defaults to read+write for user and group (0660) as far as the umask allows it.</dd> 
<dt><b>-?, -h</b></dt> 
<dd>General usage instructions</dd> 
<dt><b>-v</b></dt> 
<dd>Shows version information and exits</dd>
</dl>
<p>The following options are only available if you invoke spawn-fcgi as root:</p>
<dl> 
<dt><b>-c &lt;directory&gt;</b></dt> 
<dd>Chroot to specified directory; the Unix domain socket is created inside the chroot unless -S is given.</dd> 
<dt><b>-S</b></dt> 
<dd>Create Unix domain socket before chroot().</dd> 
<dt><b>-u</b></dt> 
<dd>User ID to change to.</dd> 
<dt><b>-g</b></dt> 
<dd>Group ID to change to. Defaults to primary group of the user given for -u.</dd> 
<dt><b>-U</b></dt> 
<dd>Change user of the Unix domain socket, defaults to the value of -u. (only used if -s is given)</dd> 
<dt><b>-G</b></dt> 
<dd>Change group of the Unix domain socket, defaults to the primary group of the user given for -U; if -U wasn't given, defaults to the value of -g. (only used if -s is given)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>svc(8),</b> <b>supervise(8),</b> see https://cr.yp.to/daemontools.html</p>
<p><b>multiwatch(1),</b> see https://git.lighttpd.net/lighttpd/multiwatch</p>
