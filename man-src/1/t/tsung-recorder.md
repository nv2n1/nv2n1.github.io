---

title: "tsung-recorder(1)"
name: "tsung-recorder"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsung-recorder/"
description: "tsung-recorder – Proxy recorder for the tsung load testing tool."
---

<p>tsung-recorder – Proxy recorder for the tsung load testing tool.</p> <h2>SYNOPSIS</h2>
<pre><code>tsung-recorder [ -l log file ] [ -r command ] [ -p plugin ] [ -L listen port ] [ -I IP ] [ -P port ] [ -u ] [ start|stop|restart|record_tag ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tsung</b> is a distributed load testing tool. It is protocol-independent and can currently be used to stress and benchmark HTTP, WebDAV, LDAP, PostgreSQL, MySQL and Jabber/XMPP servers. <b>tsung-recorder</b> can be used to record sessions (only for HTTP, WebDAV and Postgresql) that can be edited and replayed later by tsung</p>
<p>tsung-recorder is a proxy that records a session in the tsung native XML format; it can be used by your favorite client (browser in the case of the http plugin).</p>
<dl> 
<dt><b>start</b></dt> 
<dd>start the proxy recorder (listening port is 8090). By default the HTTP recorder is started. With the <b>-p</b> option, you can select another plugin. The resulting files will be created as <i>~/.tsung/tsung_recorderYYYMMDD-HH:MM.xml</i>; if it doesn't work, take a look at <i>~/.tsung/log/tsung.log-tsunami_recorder@hostname</i></dd> 
<dt><b>stop</b></dt> 
<dd>stop the proxy recorder</dd> 
<dt><b>record_tag value</b></dt> 
<dd>add a string (comment or tag) while recording a session. This is useful for example to add transaction tag while recording a session.</dd>
</dl> <h2>MANUAL</h2>
<p>A manual should be available at <i>/usr/share/doc/tsung/user_manual.html</i>. It is also available online at</p>
 
<pre>http://tsung.erlang-projects.org/user_manual.html

</pre>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-l logfile</b></dt> 
<dd>Specifies the log file to use. The default log file name is <i>~/tsung/log/tsung.log</i></dd> 
<dt><b>-p plugin</b></dt> 
<dd>Specifies the plugin used for the recorder. Default is http, available: http, pgsql, webdav</dd> 
<dt><b>-L port</b></dt> 
<dd>Listening port for the recorder. Default is 8090</dd> 
<dt><b>-I IP</b></dt> 
<dd>For the pgsql recorder (or parent proxy): server IP. default is 127.0.0.1</dd> 
<dt><b>-P port</b></dt> 
<dd>For the pgsql recorder (or parent proxy): server port. Default is 5432</dd> 
<dt><b>-u</b></dt> 
<dd>For the http recorder: use a parent proxy</dd>
</dl> <h2>BUGS</h2>
<p>Please reports bugs to the mailing list &lt;tsung-users@process-one.net&gt;, see</p>
 
<pre>https://lists.process-one.net/mailman/listinfo/tsung-users

</pre> <p>for archives.</p> <h2>SEE ALSO</h2>
<p><b>erlang</b>(3) and <b><a href="/docs/linux/man/1-tsung/">tsung</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Tsung</b> is written by Nicolas Niclausse &lt;nicolas@niclux.org&gt;. Contributors list is available in <i>/usr/share/doc/tsung/CONTRIBUTORS</i></p>
