---
title: "dlt-daemon(1)"
name: "dlt-daemon"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-daemon/"
description: "dlt-daemon – Diagnostic Log and Trace daemon"
---

<p><b>dlt-daemon</b> - Diagnostic Log and Trace daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-daemon [-h] [-d] [-c filename] [-t directory] [-p port] [-a filename]</code></pre><h2>DESCRIPTION</h2>
<p>The DLT daemon is the central place where logs and traces are gathered from different applications, stored temporarily or permanently and transferred to a DLT client application, which can run directly on the COVESA system or more likely on a external tester device.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-d</dt> 
<dd>Daemonize, needed in System V init systems.</dd> 
<dt>-c</dt> 
<dd>Load an alternative configuration file. By default the configuration file /etc/dlt.conf is loaded.</dd> 
<dt>-t</dt> 
<dd>Directory for local fifo and user-pipes (Default: /tmp). Applications wanting to connect to a daemon using a custom directory need to be started with the environment variable DLT_PIPE_DIR set appropriately.</dd> 
<dt>-p</dt> 
<dd>Port to monitor for incoming requests (Default: 3490) Applications wanting to connect to a daemon using a custom port need to be started with the environment variable DLT_DAEMON_TCP_PORT set appropriately.</dd> 
<dt>-a</dt> 
<dd>Load an alternative configuration for app id log level defaults. By default, the configuration file /etc/dlt-log-levels.conf is loaded.</dd> 
<dt>-l</dt> 
<dd>Load an alternative trace load configuration file. By default the configuration file /etc/dlt-trace-load.conf is loaded.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start DLT daemon in background mode: <b>dlt-daemon -d</b></p>
<p>Start DLT daemon with own configuration: <b>dlt-daemon -c</b> <b>~/my-dlt-configuration.cfg</b></p>
<p>Start DLT daemon with custom pipes directory: <b>dlt-daemon -t</b> <b>~/dlt_pipes</b></p>
<p>Start DLT daemon listening on custom port 3500: <b>dlt-daemon -p</b> <b>3500</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt.conf(5)</b>, <b>dlt-system(1)</b></p>
