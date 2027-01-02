---
title: "public-inbox-daemon(8)"
name: "public-inbox-daemon"
section: "8"
letter: "p"
url: "/docs/linux/man/8-public-inbox-daemon/"
description: "public-inbox-daemon – common usage for public-inbox network daemons"
---

<p>public-inbox-daemon – common usage for public-inbox network daemons</p> <h2>SYNOPSIS</h2>
<pre><code>        public-inbox-netd
        public-inbox-httpd
        public-inbox-imapd
        public-inbox-nntpd
        public-inbox-pop3d</code></pre><h2>DESCRIPTION</h2>
<p>This manual describes common options and behavior for public-inbox network daemons. Network daemons for public-inbox provide read-only IMAP, HTTP, NNTP and POP3 access to public-inboxes. Write access to a public-inbox will never be required to run these.</p>
<p>These daemons are implemented with a common core using non-blocking sockets and optimized for fairness; even with thousands of connected clients over slow links.</p>
<p>They also provide graceful shutdown/upgrade support to avoid breaking existing connections during software upgrades.</p>
<p>These daemons may also utilize multiple pre-forked worker processes to take advantage of multiple CPUs.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l [PROTOCOL://]ADDRESS[?opt1=val1,opt2=val2]</dt> 
 
<dt>--listen [PROTOCOL://]ADDRESS[?opt1=val1,opt2=val2]</dt> 
<dd>This takes an absolute path to a Unix socket or HOST:PORT to listen on. For example, to listen to TCP connections on port 119, use: &quot;-l 0.0.0.0:119&quot;. This may also point to a Unix socket (&quot;-l /path/to/http.sock&quot;) for a reverse proxy like <b><a href="/docs/linux/man/8-nginx/">nginx</a></b>(8) to use. <p>May be specified multiple times to allow listening on multiple sockets.</p> <p>Unless per-listener options are used (required for <b>public-inbox-netd</b>(1)), this does not need to be specified at all if relying on <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5) or similar,</p> <p>Per-listener options may be specified after &quot;?&quot; as &quot;KEY=VALUE&quot; pairs delimited by &quot;,&quot;. See <b>public-inbox-netd</b>(1) for documentation on the &quot;cert=&quot;, &quot;key=&quot;, &quot;env.NAME=VALUE&quot;, &quot;out=&quot;, &quot;err=&quot;, and &quot;psgi=&quot; options available.</p> <p>Default: server-dependent unless socket activation is used with <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or similar (see <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5)).</p> </dd> 
<dt>-1</dt> 
 
<dt>--stdout PATH</dt> 
<dd>Specify an appendable path to redirect stdout descriptor (1) to. Using this is preferable to setting up the redirect externally (e.g. &gt;&gt;/path/to/log in shell) since it allows SIGUSR1 to be handled (see &quot;SIGNALS&quot; in SIGNALS below). <p>&quot;out=&quot; may also be specified on a per-listener basis.</p> <p>Default: /dev/null with &quot;--daemonize&quot;, inherited otherwise</p> </dd> 
<dt>-2 PATH</dt> 
 
<dt>--stderr PATH</dt> 
<dd>Like &quot;--stdout&quot;, but for the stderr descriptor (2). <p>&quot;err=&quot; may also be specified on a per-listener basis.</p> <p>Default: /dev/null with &quot;--daemonize&quot;, inherited otherwise</p> </dd> 
<dt>-W</dt> 
 
<dt>--worker-processes</dt> 
<dd>Set the number of worker processes. <p>Normally, this should match the number of CPUs on the system to take full advantage of the hardware. However, users of memory-constrained systems may want to lower this.</p> <p>Setting this to zero (&quot;-W0&quot;) disables the master/worker split; saving some memory but removing the ability to use SIGTTIN to increase worker processes or have the worker restarted by the master on crashes.</p> <p>Default: 1</p> </dd> 
<dt>--cert /path/to/cert</dt> 
<dd>The default TLS certificate for HTTPS, IMAPS, NNTPS, POP3S and/or STARTTLS support if the &quot;cert&quot; option is not given with &quot;--listen&quot;. <p>Well-known TCP ports automatically get TLS or STARTTLS support If using systemd-compatible socket activation and a TCP listener on port well-known ports (563 is inherited, it is automatically NNTPS when this option is given. When a listener on port 119 is inherited and this option is given, it automatically gets STARTTLS support.</p> </dd> 
<dt>--key /path/to/key</dt> 
<dd>The default TLS certificate key for the default &quot;--cert&quot; or per-listener &quot;cert=&quot; option. The private key may be concatenated into the path used by the cert, in which case this option is not needed.</dd>
</dl> <h2>SIGNALS</h2>
<p>Most of our signal handling behavior is copied from <b><a href="/docs/linux/man/8-nginx/">nginx</a></b>(8) and/or <b>starman</b>(1); so it is possible to reuse common scripts for managing them.</p>
<dl> 
<dt>SIGUSR1</dt> 
<dd>Reopens log files pointed to by --stdout and --stderr options.</dd> 
<dt>SIGUSR2</dt> 
<dd>Spawn a new process with the intention to replace the running one. See &quot;UPGRADING&quot; below.</dd> 
<dt>SIGHUP</dt> 
<dd>Reload config files associated with the process. (Note: broken for <b>public-inbox-httpd</b>(1) only in &lt;= 1.6)</dd> 
<dt>SIGTTIN</dt> 
<dd>Increase the number of running workers processes by one.</dd> 
<dt>SIGTTOU</dt> 
<dd>Decrease the number of running worker processes by one.</dd> 
<dt>SIGWINCH</dt> 
<dd>Stop all running worker processes. SIGHUP or SIGTTIN may be used to restart workers.</dd> 
<dt>SIGQUIT</dt> 
<dd>Gracefully terminate the running process.</dd>
</dl>
<p>SIGTTOU, SIGTTIN, SIGWINCH all have no effect when worker processes are disabled with &quot;-W0&quot; on the command-line.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd> 
<dt>LISTEN_FDS, LISTEN_PID</dt> 
<dd>Used by systemd (and compatible) installations for socket activation. See <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5) and <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3).</dd> 
<dt>PERL_INLINE_DIRECTORY</dt> 
<dd>Pointing this to point to a writable directory enables the use of Inline and Inline::C extensions which may provide platform-specific performance improvements. Currently, this enables the use of <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2) which speeds up subprocess spawning with the Linux kernel. <p>public-inbox will never enable Inline::C automatically without this environment variable set or &quot;~/.cache/public-inbox/inline-c&quot; created by a user. See Inline and Inline::C for more details.</p> </dd>
</dl> <h2>UPGRADING</h2>
<p>There are two ways to upgrade a running process.</p>
<p>Users of process management systems with socket activation (<b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or similar) may rely on multiple instances For systemd, this means using two (or more) '@' instances for each service (e.g. &quot;SERVICENAME@INSTANCE&quot;) as documented in <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5).</p>
<p>Users of traditional SysV init may use SIGUSR2 to spawn a replacement process and gracefully terminate the old process using SIGQUIT.</p>
<p>In either case, the old process will not truncate running responses; so responses to expensive requests do not get interrupted and lost.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-httpd</b>(1), <b>public-inbox-imapd</b>(1), <b>public-inbox-nntpd</b>(1), <b>public-inbox-pop3d</b>(1), <b>public-inbox-netd</b>(1)</p>
