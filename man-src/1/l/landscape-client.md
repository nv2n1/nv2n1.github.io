---
title: "landscape-client(1)"
name: "landscape-client"
section: "1"
letter: "l"
url: "/docs/linux/man/1-landscape-client/"
description: "landscape-client – Landscape system client"
---

<p><b>landscape-client </b>- Landscape system client <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>landscape-client [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>landscape-client</b> is the client program for the landscape system management software. The client is responsible for communicating system information to the landscape server and executing remote management commands on the system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b><b>-c</b> FILE, <b>--config</b>=FILE</b></dt> 
<dd>Use config from this file (any command line <i>options</i> override settings from the file). (default: ’/etc/landscape/client.conf')</dd> 
<dt><b><b>-d</b> PATH, <b>--data-path</b>=PATH</b></dt> 
<dd>The directory to store data files in (default: ’/var/lib/landscape/client/').</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Do not log to the standard output.</dd> 
<dt><b><b>-l</b> FILE, <b>--log-dir</b>=FILE</b></dt> 
<dd>The directory to write log files to (default: ’/var/log/landscape').</dd> 
<dt><b><b>--log-level</b>=LOG_LEVEL</b></dt> 
<dd>One of debug, info, warning, error or critical.</dd> 
<dt><b><b>-u</b> URL, <b>--url</b>=URL</b></dt> 
<dd>The server URL to connect to.</dd> 
<dt><b><b>--ping-url</b>=PING_URL</b></dt> 
<dd>The URL to perform lightweight exchange initiation with.</dd> 
<dt><b><b>-k</b> SSL_PUBLIC_KEY, <b>--ssl-public-key</b>=SSL_PUBLIC_KEY</b></dt> 
<dd>The public SSL key is a CA Certificate to verify the server. Only used if the given server URL is https.</dd> 
<dt><b><b>--ignore-sigusr1</b></b></dt> 
<dd>Ignore SIGUSR1 signal to rotate logs.</dd> 
<dt><b><b>--daemon</b></b></dt> 
<dd>Fork and run in the background.</dd> 
<dt><b><b>--pid-file</b>=PID_FILE</b></dt> 
<dd>The file to write the PID to.</dd> 
<dt><b><b>--monitor-only</b></b></dt> 
<dd>Don't enable management features. This is useful if you want to run the client as a non-root user.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To run the client in the foreground, with all logging data printed to standard I/O:</p>

<pre>  landscape-client
</pre><p>To run the client in the background with a particular configuration file:</p>
<pre>  landscape-client --config=my.conf --daemon
</pre><p>To run the client in the foreground, with a configuration file, but overriding the bus option:</p>
<pre>  landscape-client --config=my.conf --bus=session
</pre><p>If you want to run the client in non-root mode, please use <b>--monitor-only</b> (or add it to the config file as monitor_only = True) and add the user you want to run as to the /etc/default/<b>landscape-client</b> file:</p>
<pre>  DAEMON_USER=landscape
</pre> <h2>SEE ALSO</h2>
<p>landscape-config (1)</p> <h2>AUTHOR</h2>
<p>Landscape Development Team &lt;landscape-team@canonical.com&gt;</p>
