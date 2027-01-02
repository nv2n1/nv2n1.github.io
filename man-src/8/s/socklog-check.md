---
title: "socklog-check(8)"
name: "socklog-check"
section: "8"
letter: "s"
url: "/docs/linux/man/8-socklog-check/"
description: "socklog-check – checks for the availability of a socklog(8) service."
---

<p>socklog-check – checks for the availability of a socklog(8) service.</p> <h2>SYNOPSIS</h2>
<pre><code>socklog-check [-v] [unix [address]]</code></pre><h2>DESCRIPTION</h2>
<p><b>socklog-check</b> attempts to connect to a <b>socklog</b>(8) unix service and reports whether the connection attempt succeeded or not.</p>
<p>It connects to the datagram oriented unix domain socket <i>address</i>, and reports success through the return code. If <i>address</i> is not specified, <b>socklog-check</b> attempts to connect to <i>/dev/log</i>.</p>
<p>When running services that use the syslog facility under runit's service supervision, <b>socklog-check</b> should be added to the top of the service's run script to ensure that no syslog messages are generated until a syslog service is up and running to process the messages, e.g.:</p>
<p> <br/> #!/bin/sh <br/> socklog-check || exit 1 <br/> exec service_using_syslog</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose message to standard error.</dd>
</dl> <h2>EXIT CODES</h2>
<p>On success <b>socklog-check</b> returns 0.</p>
<p>On error, <b>socklog-check</b> prints a message to standard error and exits 111.</p> <h2>SEE ALSO</h2>
<p>socklog(8), socklog-conf(8), svlogd(8), tryto(1), uncat(1), sv(8), runsv(8), runsvdir(8)</p>
<p> <br/> https://smarden.org/socklog/ <br/> https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
