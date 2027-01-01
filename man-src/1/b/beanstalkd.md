---

title: "beanstalkd(1)"
name: "beanstalkd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beanstalkd/"
description: "beanstalkd – simple, fast work queue"
---

<p><b>beanstalkd</b> - simple, fast work queue</p> <h2>SYNOPSIS</h2>
<pre><code>beanstalkd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Beanstalkd</b> is a simple work-queue service. Its interface is generic, though it was originally designed for reducing the latency of page views in high-volume web applications by running time-consuming tasks asynchronously.</p>
<p>When started, <b>beanstalkd</b> opens a socket (or uses a file descriptor provided by the <a href="/docs/linux/man/1-init/">init</a>(1) system, see <i>#ENVIRONMENT</i>) and listens for incoming connections. For each connection, it reads a sequence of commands to create, reserve, delete, and otherwise manipulate &quot;jobs&quot;, units of work to be done. See file <b>doc/protocol.txt</b> in the <b>beanstalkd</b> distribution for a thorough description of the meaning and format of the <b>beanstalkd</b> protocol.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>path</i></dt> 
<dd>Use a binlog to keep jobs on persistent storage in directory <i>path</i>. Upon startup, <b>beanstalkd</b> will recover any binlog that is present in <i>path</i>, then, during normal operation, append new jobs and changes in state to the binlog.</dd> 
<dt><b>-f</b> <i>ms</i></dt> 
<dd>Call <a href="/docs/linux/man/2-fsync/">fsync</a>(2) at most once every <i>ms</i> milliseconds. Larger values for <i>ms</i> reduce disk activity and improve speed at the cost of safety. A power failure could result in the loss of up to <i>ms</i> milliseconds of history.</dd>
<dd>A <i>ms</i> value of 0 will cause <b>beanstalkd</b> to call fsync every time it writes to the binlog.</dd> 
 
<dd>The default behavior is to sync every 50 ms.</dd> 
 
<dd>(This option has no effect without <b>-b</b>.)</dd></dl>
<dl> 
<dt><b>-F</b></dt> 
<dd>Never call <a href="/docs/linux/man/2-fsync/">fsync</a>(2). Equivalent to <b>-f</b> with an infinite <i>ms</i> value.</dd>
<dd>(This option has no effect without <b>-b</b>.)</dd></dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show a brief help message and exit.</dd> 
<dt><b>-l</b> <i>addr</i></dt> 
<dd>Listen on address <i>addr</i> (default is 0.0.0.0).</dd>
<dd>When <i>addr</i> starts with &quot;unix:&quot;, the unprefixed value of it will be used as the local filesystem path to create a UNIX socket instead of a TCP socket. In this case the value of <b>-p</b> will be ignored.</dd> 
 
<dd>(Option <b>-l</b> has no effect if sd-daemon(5) socket activation is being used. See also <i>#ENVIRONMENT</i>.)</dd></dl>
<dl> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Listen on TCP port <i>port</i> (default is 11300).</dd>
<dd>(Option <b>-p</b> has no effect if sd-daemon(5) socket activation is being used. See also <i>#ENVIRONMENT</i>.)</dd></dl>
<dl> 
<dt><b>-s</b> <i>bytes</i></dt> 
<dd>The size in bytes of each binlog file.</dd>
<dd>(This option has no effect without <b>-b</b>.)</dd></dl>
<dl> 
<dt><b>-u</b> <i>user</i></dt> 
<dd>Become the user <i>user</i> and its primary group.</dd> 
<dt><b>-V</b></dt> 
<dd>Increase verbosity. May be used more than once to produce more verbose output. The output format is subject to change.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version string and exit.</dd> 
<dt><b>-z</b> <i>bytes</i></dt> 
<dd>The maximum size in bytes of a job.</dd> 
<dt><b>-c</b></dt> 
<dd>This flag has no effect. It is kept for historical compatibility only.</dd> 
<dt><b>-n</b></dt> 
<dd>This flag has no effect. It is kept for historical compatibility only.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LISTEN_PID</b>, <b>LISTEN_FDS</b></dt> 
<dd>These variables can be set by <a href="/docs/linux/man/1-init/">init</a>(1). See <a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a>(3) for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a>(3), <a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a>(3)</p>
<p>Files <b>README.md</b> and <b>doc/protocol.txt</b> in the <b>beanstalkd</b> distribution.</p>
<p><i>https://beanstalkd.github.io/</i></p> <h2>AUTHOR</h2>
<p><b>Beanstalkd</b> is written by Keith Rarick and maintained by the community at <i>https://github.com/beanstalkd/beanstalkd/issues</i></p>
