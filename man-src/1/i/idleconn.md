---
title: "idleconn(1)"
name: "idleconn"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idleconn/"
description: "idleconn – tool for opening any number of idle connections"
---

<p><b>idleconn </b>- tool for opening any number of idle connections <b></b></p> <h2>SYNOPSIS</h2>
<pre><code> idleconn &lt;server&gt; &lt;port&gt; &lt;numidle&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>idleconn</b> is part of httperf suite and is useful to simulate a large number of concurrent and idle connections. It can establish a set of persistent connections, each of which generated periodic requests to the server. The effect is that at all times, some of the connections were active while the rest were idle, and these active and idle connection sets kept changing with time. (This paragraph was extracted and adapted from the article &quot;Scalability of Linux Event-Dispatch Mechanisms&quot; (HPL-2000-174), written by Abhishek Chandra and David Mosberger).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>server</b></dt> 
<dd>IP of the server to connect.</dd> 
<dt><b>port</b></dt> 
<dd>Port used by server.</dd> 
<dt><b>numidle</b></dt> 
<dd>Number of idle process to be generated.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This is a simple example how to use <b>idleconn</b>:</p>

<pre>    $ ./idleconn 192.168.1.1 80 100
</pre><p>It would open and maintain 100 idle connections to a web server, listening on port 80, using the IP address 192.168.1.1.</p><h2>SEE ALSO</h2>
<p><b>httperf</b>(1)</p> <h2>AUTHOR</h2>
<p>The httperf was written by David Mosberger-Tang, Hewlett-Packard Company and Contributors.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
