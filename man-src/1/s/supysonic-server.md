---
title: "supysonic-server(1)"
name: "supysonic-server"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supysonic-server/"
description: "supysonic-server – Python implementation of the Subsonic server API"
---

<p>supysonic-server – Python implementation of the Subsonic server API</p> <h2>SYNOPSIS</h2>
<pre><code>supysonic-server [--server gevent | gunicorn | waitress] [--host &lt;hostname&gt;] [--port &lt;port&gt;] [--socket &lt;path&gt;] [--processes &lt;n&gt;] [--threads &lt;n&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>supysonic-server</b> is the main supysonic's component, allowing to serve content to clients. It is actually a basic wrapper over <b>Gevent</b>, <b>Gunicorn</b> or <b>Waitress</b>, requiring at least one of them to be installed to run.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-S</b> &lt;<i>name</i>&gt;, <b>--server</b> &lt;<i>name</i>&gt;</dt> 
<dd>Specify which WSGI server to use. &lt;<i>name</i>&gt; must be one of <b>gevent</b>, <b>gunicorn</b> or <b>waitress</b> and the matching package must then be installed. If the option isn't provided, the first one available will be used.</dd> 
<dt><b>-h</b> &lt;<i>hostname</i>&gt;, <b>--host</b> &lt;<i>hostname</i>&gt;</dt> 
<dd>Hostname or IP address on which to listen. The default is <b>0.0.0.0</b> which means to listen on all IPv4 interfaces on this host. Cannot be used with <b>--socket</b>.</dd> 
<dt><b>-p</b> &lt;<i>port</i>&gt;, <b>--port</b> &lt;<i>port</i>&gt;</dt> 
<dd>TCP port on which to listen. Default is <b>5722</b>. Cannot be used with <b>--socket</b>.</dd> 
<dt><b>-s</b> &lt;<i>path</i>&gt;, <b>--socket</b> &lt;<i>path</i>&gt;</dt> 
<dd>Path of a Unix socket on which to bind to. If a path is specified, a Unix domain socket is made instead of the usual inet domain socket. Cannot be used with <b>--host</b> or <b>--port</b>. Not available on Windows.</dd> 
<dt><b>--processes</b> &lt;<i>n</i>&gt;</dt> 
<dd>Number of worker processes to spawn. Only applicable when using the <b>Gunicorn</b> WSGI server.</dd> 
<dt><b>--threads</b> &lt;<i>n</i>&gt;</dt> 
<dd>The number of worker threads for handling requests. Only applicable when using the <b>Gunicorn</b> or <b>Waitress</b> WSGI server.</dd>
</dl><h2>BUGS</h2>
<p>Bugs can be reported to your distribution's bug tracker or upstream at <i>https://github.com/spl0k/supysonic/issues</i>.</p> <h2>SEE ALSO</h2>
<p><b>supysonic-cli (1)</b></p> <h2>AUTHOR</h2>
<p>Alban Féron</p> <h2>COPYRIGHT</h2>
<p>2013-2023, Alban Féron</p>
