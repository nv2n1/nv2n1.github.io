---

title: "deluge-web(1)"
name: "deluge-web"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deluge-web/"
description: "deluge-web – A BitTorrent client web interface"
---

<p>deluge-web – A BitTorrent client web interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>deluge-web [options]</code></pre><h2>DESCRIPTION</h2>
<p>Deluge utilizes a client/server model, with <b>deluged</b> being the daemon process and <b>deluge-web</b> being used to launch an ajax web based user-interface.</p>
<p>By default <b>deluge-web</b> will run as a background daemon, use the <b>-d</b> option to run process in foreground.</p>
<p>The default password is <b>deluge</b> and serves <b>http://localhost:8112</b> web page.</p>
 <h2>OPTIONS</h2> <h3>Config Options</h3>
<dl> 
<dt><b>-c </b><i>path</i><b>, <b>--config=</b></b><i><b>path</b></i></dt> 
<dd>Set the config directory location.  </dd>
</dl> <h3>Web Options</h3>
<dl> 
<dt><b>-i </b><i>ip_address</i><b>, <b>--interface=</b></b><i><b>ip_address</b></i></dt> 
<dd>IP address for web server to listen on</dd> 
<dt><b>-p </b><i>port</i><b>, <b>--port=</b></b><i><b>port</b></i></dt> 
<dd>Port for web server to listen on</dd> 
<dt><b>-b </b><i>path</i><b>, <b>--base=</b></b><i><b>path</b></i></dt> 
<dd>Set the base path that the web ui is running on (proxying)</dd> 
<dt><b>--ssl</b></dt> 
<dd>Forces the webserver to use ssl</dd> 
<dt><b>--no-ssl</b></dt> 
<dd>Forces the webserver to disable ssl  </dd>
</dl> <h3>Logging Options</h3>
<dl> 
<dt><b>-l </b><i>file</i><b>, <b>--logfile=</b></b><i><b>file</b></i></dt> 
<dd>Output to specified logfile instead of stdout</dd> 
<dt><b>-L </b><i>loglevel</i><b>, <b>--loglevel=</b></b><i><b>loglevel</b></i></dt> 
<dd>Set the log level (default is error): <b>none, info, warning, error, debug</b></dd> 
<dt><b>-q, <b>--quiet</b></b></dt> 
<dd>Sets the log level to <b>none</b>, same as <b>-L none</b></dd> 
<dt><b>--logrotate[<b>=</b><i>max-size</i>]</b></dt> 
<dd>Enable logfile rotation, with optional maximum logfile size, default: 2M (Logfile rotation count is 5)</dd> 
<dt><b>--profile[<b>=</b><i>file</i>]</b></dt> 
<dd>Profile with cProfile. Outputs to stdout unless a filename is specified  </dd>
</dl> <h3>Process Control Options:</h3>
<dl> 
<dt><b>-P </b><i>file</i><b>, <b>--pidfile=</b></b><i><b>file</b></i></dt> 
<dd>Pidfile to store the process id</dd> 
<dt><b>-d, <b>--do-not-daemonize</b></b></dt> 
<dd>Do not daemonize (fork) this process</dd> 
<dt><b>-U, <b>--user=</b></b><i><b>user</b></i></dt> 
<dd>Change to this user on startup (Requires root)</dd> 
<dt><b>-g, <b>--group=</b></b><i><b>group</b></i></dt> 
<dd>Change to this group on startup (Requires root)  </dd>
</dl> <h3>Help Options</h3>
<dl> 
<dt><b>-V, <b>--version</b></b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h, <b>--help</b></b></dt> 
<dd>Show help message and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-deluge/">deluge</a></b>(1), <b><a href="/docs/linux/man/1-deluged/">deluged</a></b>(1), <b><a href="/docs/linux/man/1-deluge-console/">deluge-console</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>Deluge Team: http://www.deluge-torrent.org</b></p>
