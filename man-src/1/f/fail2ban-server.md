---

title: "fail2ban-server(1)"
name: "fail2ban-server"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fail2ban-server/"
description: "fail2ban-server – start the server"
---

<p>fail2ban-server – start the server</p> <h2>SYNOPSIS</h2>
<pre><code>fail2ban-server [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Fail2Ban v1.1.0 reads log file that contains password failure report and bans the corresponding IP addresses using firewall rules.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--conf</b> &lt;DIR&gt;</dt> 
<dd>configuration directory</dd> 
<dt><b>-s</b>, <b>--socket</b> &lt;FILE&gt;</dt> 
<dd>socket path</dd> 
<dt><b>-p</b>, <b>--pidfile</b> &lt;FILE&gt;</dt> 
<dd>pidfile path</dd> 
<dt><b>--pname</b> &lt;NAME&gt;</dt> 
<dd>name of the process (main thread) to identify instance (default fail2ban-server)</dd> 
<dt><b>--loglevel</b> &lt;LEVEL&gt;</dt> 
<dd>logging level</dd> 
<dt><b>--logtarget</b> &lt;TARGET&gt;</dt> 
<dd>logging target, use file-name or stdout, stderr, syslog or sysout.</dd>
</dl>
<p><b>--syslogsocket</b> auto|&lt;FILE&gt;</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>dump configuration. For debugging</dd> 
<dt><b>--dp</b>, <b>--dump-pretty</b></dt> 
<dd>dump the configuration using more human readable representation</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test configuration (can be also specified with start parameters)</dd> 
<dt><b>-i</b></dt> 
<dd>interactive mode</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-q</b></dt> 
<dd>decrease verbosity</dd> 
<dt><b>-x</b></dt> 
<dd>force execution of the server (remove socket file)</dd> 
<dt><b>-b</b></dt> 
<dd>start server in background (default)</dd> 
<dt><b>-f</b></dt> 
<dd>start server in foreground</dd> 
<dt><b>--async</b></dt> 
<dd>start server in async mode (for internal usage only, don't read configuration)</dd> 
<dt><b>--timeout</b></dt> 
<dd>timeout to wait for the server (for internal usage only, don't read configuration)</dd> 
<dt><b>--str2sec</b> &lt;STRING&gt;</dt> 
<dd>convert time abbreviation format to seconds</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version (<b>-V</b> returns machine-readable short format)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via Debian bug tracking system <i>http://www.debian.org/Bugs/</i> .</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fail2ban-client/">fail2ban-client</a>(1)</p>
