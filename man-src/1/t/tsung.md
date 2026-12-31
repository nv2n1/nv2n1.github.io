---

title: "tsung(1)"
name: "tsung"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsung/"
description: "tsung – A distributed multi-protocol load testing tool."
---

<p>tsung – A distributed multi-protocol load testing tool.</p> <h2>SYNOPSIS</h2>
<pre><code>tsung [ -f configuration file ] [ -l log dir ] [ -m filename ] [ -r command ] [ -X directory ] [ -w delay ] [ -L lifetime ] [ -s ] [ -n ] [ -k ] [ -v ] [ -6 ] [ -h ] [ start|stop|debug|status ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tsung</b> is a distributed load testing tool. It is protocol-independent and can currently be used to stress and benchmark HTTP, WebDAV, LDAP, PostgreSQL, MySQL and Jabber/XMPP servers.</p>
<p>It simulates user behaviour using an XML description file, reports many measurements in real time (statistics can be customized with transactions, and graphics generated using gnuplot).</p>
<p>For HTTP, it supports 1.0 and 1.1, has a proxy mode to record sessions, supports GET and POST methods, Cookies, and Basic WWW-authentication. It also has support for SSL.</p>
<p>Several config examples can be found in <i>/usr/share/doc/tsung/examples/</i>.</p>
<dl> 
<dt><b>start</b></dt> 
<dd>start tsung load testing</dd> 
<dt><b>debug</b></dt> 
<dd>start tsung with an interactive erlang shell</dd> 
<dt><b>stop</b></dt> 
<dd>stop tsung</dd> 
<dt><b>status</b></dt> 
<dd>print current status of a running instance of tsung (must be run on the controller host)</dd>
</dl> <h2>MANUAL</h2>
<p>A manual should be available at <i>/usr/share/doc/tsung/user_manual.html</i>. It is also available online at</p>
 
<pre>http://tsung.erlang-projects.org/user_manual.html

</pre>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-f filename</b></dt> 
<dd>specifies the configuration file to use. The default file name is <i>~/.tsung/tsung.xml</i>. Use - for standard input</dd> 
<dt><b>-l logdir</b></dt> 
<dd>Specifies the log directory to use. The default log dir name is <i>~/.tsung/log/YYYYMMDD-HHMM/</i></dd> 
<dt><b>-m monitoring_file</b></dt> 
<dd>Specifies the monitoring log file name to use. The default log file name is <i>tsung.log</i>. Use - for standard output</dd> 
<dt><b>-r command</b></dt> 
<dd>Specifies an alternative to ssh (rsh for ex.) for starting a slave node on a remote host</dd> 
<dt><b>-i id</b></dt> 
<dd>set controller id (default is empty). Needed to start several controllers on the same host.</dd> 
<dt><b>-F</b></dt> 
<dd>Use long names for erlang nodes (FQDN)</dd> 
<dt><b>-s</b></dt> 
<dd>Enable erlang smp on client nodes</dd> 
<dt><b>-p</b></dt> 
<dd>set maximum erlang processes per vm (default is 250000)</dd> 
<dt><b>-X directory</b></dt> 
<dd>add additional erlang load paths (multiple -X arguments allowed)</dd> 
<dt><b>-L lifetime</b></dt> 
<dd>SSL session lifetime in seconds (600 sec by default)</dd> 
<dt><b>-w delay</b></dt> 
<dd>warmup delay in seconds (1 sec by default)</dd> 
<dt><b>-v</b></dt> 
<dd>Show version</dd> 
<dt><b>-n</b></dt> 
<dd>disable web GUI</dd> 
<dt><b>-k</b></dt> 
<dd>keep web GUI (and controller) alive after the test has finished</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 for tsung internal communications</dd> 
<dt><b>-h</b></dt> 
<dd>Show usage</dd>
</dl> <h2>BUGS</h2>
<p>Please reports bugs to the mailing list &lt;tsung-users@process-one.net&gt;, see</p>
 
<pre>https://lists.process-one.net/mailman/listinfo/tsung-users

</pre> <p>for archives. You can also use the issue tracker</p>
 
<pre>https://github.com/processone/tsung/issues

</pre>  <h2>SEE ALSO</h2>
<p><b>erlang</b>(3)</p> <h2>AUTHORS</h2>
<p><b>Tsung</b> is written by Nicolas Niclausse &lt;nicolas@niclux.org&gt;. Contributors list is available in <i>/usr/share/doc/tsung/CONTRIBUTORS</i></p>
