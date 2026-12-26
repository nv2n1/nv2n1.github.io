---
title: "lighttpd(8)"
name: "lighttpd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lighttpd/"
description: "lighttpd – a fast, secure and flexible web server"
---

<p>lighttpd – a fast, secure and flexible web server</p> <h2>SYNOPSIS</h2>
<pre><code>lighttpd [-ptDvVh] -f configfile
    [-m moduledir]</code></pre><h2>DESCRIPTION</h2>
<p><b>lighttpd</b> (pronounced 'lighty') is an advanced HTTP daemon that aims to be secure, fast, compliant and very flexible. It has been optimized for high performance. Its feature set includes, but is not limited to, FastCGI, CGI, basic and digest HTTP authentication, output compression, URL rewriting.</p>
<p>This manual page only lists the command line arguments. For details on how to configure <b>lighttpd</b> and its modules see the files in the doc-directory.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-f </b> <i>configfile</i></dt> 
<dd>Load configuration file <i>configfile</i>. Optionally, use <b>-f -</b> to read config from stdin; <b>-f -</b> is incompatible with <b>-1</b>.</dd> 
<dt><b>-m </b> <i>moduledir</i></dt> 
<dd>Use <i>moduledir</i> as the directory that contains modules, instead of the default.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the parsed configuration file in its internal form and exit.</dd> 
<dt><b>-t</b></dt> 
<dd>Test the configuration file for syntax errors and exit.</dd> 
<dt><b>-tt</b></dt> 
<dd>Test the configuration file for syntax errors, load and initialize modules, and exit.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not daemonize (go into background). The default is to daemonize.</dd> 
<dt><b>-i </b> <i>secs</i></dt> 
<dd>Trigger daemon graceful shutdown after <i>secs</i> of inactivity.</dd> 
<dt><b>-1</b></dt> 
<dd>Process single (one) request on stdin socket, then exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Show compile-time features and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a brief help message and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/lighttpd/lighttpd.conf</dt> 
<dd>The standard location for the configuration file.</dd> 
<dt>/run/lighttpd.pid</dt> 
<dd>The standard location for the PID of the running <b>lighttpd</b> process.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online Documentation: https://wiki.lighttpd.net/</p>
<p><a href="/docs/linux/man/1-spawn-fcgi/">spawn-fcgi</a>(1)</p>
<p><i>Hypertext Transfer Protocol -- HTTP/1.1</i>, RFC 2616.</p>
<p><i>HTTP Authentication: Basic and Digest Access Authentication</i>, RFC 2617.</p>
<p><i>The Common Gateway Interface Version 1.1</i>, RFC 3875.</p>
<p><i>The FastCGI specification</i>.</p> <h2>AUTHOR</h2>
<p>Jan Kneschke &lt;jan@kneschke.de&gt;</p>
