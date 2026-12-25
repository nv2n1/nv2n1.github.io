---
title: "nginx(8)"
name: "nginx"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nginx/"
description: "nginx – HTTP and reverse proxy server, mail proxy server"
---

<p><code>nginx</code> – HTTP and reverse proxy server, mail proxy server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nginx</code></td> <td>[<code>-?hqTtVv</code>] [<code>-c</code> <var>file</var>] [<code>-e</code> <var>file</var>] [<code>-g</code> <var>directives</var>] [<code>-p</code> <var>prefix</var>] [<code>-s</code> <var>signal</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nginx</code> (pronounced “engine x”) is an HTTP and reverse proxy server, a mail proxy server, and a generic TCP/UDP proxy server. It is known for its high performance, stability, rich feature set, simple configuration, and low resource consumption.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-?</code>, <code>-h</code></dt> 
<dd>Print help.</dd> 
<dt><code>-c</code> <var>file</var></dt> 
<dd>Use an alternative configuration <var>file</var>.</dd> 
<dt><code>-e</code> <var>file</var></dt> 
<dd>Use an alternative error log <var>file</var>. Special value <code>stderr</code> indicates that the standard error output should be used.</dd> 
<dt><code>-g</code> <var>directives</var></dt> 
<dd>Set global configuration directives. See EXAMPLES for details.</dd> 
<dt><code>-p</code> <var>prefix</var></dt> 
<dd>Set the prefix path. The default value is /usr/share/nginx.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress non-error messages during configuration testing.</dd> 
<dt><code>-s</code> <var>signal</var></dt> 
<dd>Send a signal to the master process. The argument <var>signal</var> can be one of: <code>stop</code>, <code>quit</code>, <code>reopen</code>, <code>reload</code>. The following table shows the corresponding system signals:  <dl> 
<dt><code>stop</code></dt> 
<dd><code>SIGTERM</code></dd> 
<dt><code>quit</code></dt> 
<dd><code>SIGQUIT</code></dd> 
<dt><code>reopen</code></dt> 
<dd><code>SIGUSR1</code></dd> 
<dt><code>reload</code></dt> 
<dd><code>SIGHUP</code></dd> </dl> </dd> 
<dt><code>-T</code></dt> 
<dd>Same as <code>-t</code>, but additionally dump configuration files to standard output.</dd> 
<dt><code>-t</code></dt> 
<dd>Do not run, just test the configuration file. <code>nginx</code> checks the configuration file syntax and then tries to open files referenced in the configuration file, including binding to configured listen addresses.</dd> 
<dt><code>-V</code></dt> 
<dd>Print the <code>nginx</code> version, compiler version, and configure script parameters.</dd> 
<dt><code>-v</code></dt> 
<dd>Print the <code>nginx</code> version.</dd>
</dl> <h2>SIGNALS</h2>
<p>The master process of <code>nginx</code> can handle the following signals:</p>

<dl> 
<dt><code>SIGINT</code>, <code>SIGTERM</code></dt> 
<dd>Shut down quickly.</dd> 
<dt><code>SIGHUP</code></dt> 
<dd>Reload configuration, start the new worker process with a new configuration, and gracefully shut down old worker processes.</dd> 
<dt><code>SIGQUIT</code></dt> 
<dd>Shut down gracefully.</dd> 
<dt><code>SIGUSR1</code></dt> 
<dd>Reopen log files.</dd> 
<dt><code>SIGUSR2</code></dt> 
<dd>Upgrade the <code>nginx</code> executable on the fly.</dd> 
<dt><code>SIGWINCH</code></dt> 
<dd>Shut down worker processes gracefully.</dd>
</dl>
<p>While there is no need to explicitly control worker processes normally, they support some signals too:</p>

<dl> 
<dt><code>SIGTERM</code></dt> 
<dd>Shut down quickly.</dd> 
<dt><code>SIGQUIT</code></dt> 
<dd>Shut down gracefully.</dd> 
<dt><code>SIGUSR1</code></dt> 
<dd>Reopen log files.</dd>
</dl> <h2>DEBUGGING LOG</h2>
<p>To enable a debugging log, reconfigure <code>nginx</code> to build with debugging:</p>

<p><code>./configure --with-debug ...</code></p>
<p>and then set the <code>debug</code> level of the <var>error_log</var>:</p>

<p><code>error_log /path/to/log debug;</code></p>
<p>It is also possible to enable the debugging for a particular IP address:</p> <pre>events {
	debug_connection 127.0.0.1;
}</pre> <h2>ENVIRONMENT</h2>
<p>The <code>NGINX</code> environment variable is used internally by <code>nginx</code> and should not be set directly by the user.</p> <h2>FILES</h2>
<dl> 
<dt>/run/nginx.pid</dt> 
<dd>Contains the process ID of <code>nginx</code>. The contents of this file are not sensitive, so it can be world-readable.</dd> 
<dt>/etc/nginx/nginx.conf</dt> 
<dd>The main configuration file.</dd> 
<dt>stderr</dt> 
<dd>Error log file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 on success, or 1 if the command fails.</p> <h2>EXAMPLES</h2>
<p>Test configuration file ~/mynginx.conf with global directives for PID and quantity of worker processes:</p> <pre>nginx -t -c ~/mynginx.conf \
	-g &quot;pid /var/run/mynginx.pid; worker_processes 2;&quot;</pre> <h2>SEE ALSO</h2>
<p>Documentation at http://nginx.org/en/docs/.</p>
<p>For questions and technical support, please refer to http://nginx.org/en/support.html.</p> <h2>HISTORY</h2>
<p>Development of <code>nginx</code> started in 2002, with the first public release on October 4, 2004.</p> <h2>AUTHORS</h2>
<p>Igor Sysoev &lt;<a href="mailto:igor@sysoev.ru">igor@sysoev.ru</a>&gt;.</p>
<p>This manual page was originally written by Sergey A. Osokin &lt;<a href="mailto:osa@FreeBSD.org.ru">osa@FreeBSD.org.ru</a>&gt; as a result of compiling many <code>nginx</code> documents from all over the world.</p>
