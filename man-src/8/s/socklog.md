---
title: "socklog(8)"
name: "socklog"
section: "8"
letter: "s"
url: "/docs/linux/man/8-socklog/"
description: "socklog – small and secure syslogd replacement for use with runit"
---

<p>socklog – small and secure syslogd replacement for use with runit</p> <h2>SYNOPSIS</h2>
<pre><code>socklog [-rRU] [unix] [path]
socklog [-rR] inet [ip] [port]
socklog [-rR] ucspi [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>socklog</b> is run under runit's <b>runsv</b>(8), writing syslog messages it receives from unix domain socket <i>path</i> or an inet udp socket <i>ip:<i>port</i></i> through a pipe provided by <b>runsv</b>(8) to a <b>svlogd</b>(8) process.</p>
<p><b>socklog</b> can be run as an ucspi application to listen to an unix domain stream socket and for more flexible distributed logging.</p>
<p>If the environment variables $UID and/or $GID are present, <b>socklog</b> drops permissions to those ids after creating and binding the socket (not in <i>ucspi</i> mode).</p>
<p><b>socklog</b> converts syslog facility and priority information to names (<i>facility</i>.<i>priority</i>:) as found in <i>/usr/include/syslog.h</i> at compile time if present.</p>
<p>On solaris <b>socklog</b> also accepts <i>sun_stream</i> as first argument. Please see the web page for details.</p> <h2>UNIX SOCKET</h2>
<p><b>socklog</b> [ unix ] [ <i>path</i> ]</p>
<p>Starting <b>socklog</b> with the 1st argument <i>unix</i>, <b>socklog</b> will listen to the unix domain socket <i>path</i>. If <i>path</i> is omitted, the default <i>/dev/log</i> is used.</p>
<p>The 1st argument may be omitted, default is <i>unix</i>.</p> <h2>INET SOCKET</h2>
<p><b>socklog</b> inet [ <i>ip</i> ] [ <i>port</i> ]</p>
<p>Starting <b>socklog</b> with the 1st argument <i>inet</i>, <b>socklog</b> will listen to the inet udp socket <i>ip:<i>port</i>.</i></p>
<p>If <i>ip</i> starts with 0, <b>socklog</b> will bind to all local interfaces.</p>
<p>If <i>port</i> is less or equal 1024, <b>socklog</b> must be run by root.</p>
<p><i>port</i> may be omitted, default is 514. <i>ip</i> may be omitted, default is 0.</p>
<p><b>socklog</b> prepends <i>a.b.c.d:</i> to each syslog message it receives, where <i>a.b.c.d</i> is the ip address of the connecting system.</p> <h2>UCSPI MODE</h2>
<p><b>socklog</b> ucspi [ <i>args</i> ]</p>
<p>Starting <b>socklog</b> with the 1st argument <i>ucspi</i>, <b>socklog</b> will run as an ucspi application. Normally <b>socklog</b> will only be started in <i>ucspi</i> mode by an ucspi server tool, such as <b>tcpsvd</b>(8), <b><a href="/docs/linux/man/1-tcpserver/">tcpserver</a></b>(1) or <b>unixserver</b>.</p>
<p>For each <i>arg</i>, <b>socklog</b> will prepend $<i>arg</i>: to each syslog message, if the environment variable $<i>arg</i> is present (maximum is 8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>raw. Write the raw syslog messages (no conversion of facility and priority) to the pipe, additionally to the log messages with syslog facility and priority converted to names.</dd> 
<dt><b>-R</b></dt> 
<dd>raw only. Same as -r above, but write the raw syslog messages only.</dd> 
<dt><b>-U</b></dt> 
<dd>respect umask. Don't set umask to 0 before creating a unix domain socket, but respect the current setting of <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2). This option only takes effect in unix mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sv(8), runsvdir(8), runsv(8), svlogd(8), tryto(1), uncat(1), socklog-check(8), tcpsvd(8), <a href="/docs/linux/man/1-nc/">nc</a>(1)</p>
<p> <br/> https://smarden.org/socklog/ <br/> https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
