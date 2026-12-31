---

title: "speech-dispatcher(1)"
name: "speech-dispatcher"
section: "1"
letter: "s"
url: "/docs/linux/man/1-speech-dispatcher/"
description: "speech-dispatcher – speech synthesis daemon"
---

<p>speech-dispatcher – speech synthesis daemon</p> <h2>SYNOPSIS</h2>
<pre><code>speech-dispatcher [-{d|s}] [-l {1|2|3|4|5}] [-c com_method] [-S socket_path] [-p port] [-t timeout] | [-v] | [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Speech Dispatcher <b>--</b> Common interface for Speech Synthesis (GNU GPL)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--run-daemon</b></dt> 
<dd>Run as a daemon</dd> 
<dt><b>-s</b>, <b>--run-single</b></dt> 
<dd>Run as single application</dd> 
<dt><b>-a</b>, <b>--spawn</b></dt> 
<dd>Start only if autospawn is not disabled</dd> 
<dt><b>-l</b>, <b>--log-level</b></dt> 
<dd>Set log level (between 1 and 5)</dd> 
<dt><b>-L</b>, <b>--log-dir</b></dt> 
<dd>Set path to logging</dd> 
<dt><b>-c</b>, <b>--communication-method</b></dt> 
<dd>Communication method to use ('unix_socket' or 'inet_socket')</dd> 
<dt><b>-S</b>, <b>--socket-path</b></dt> 
<dd>Socket path to use for 'unix_socket' method (filesystem path or 'default')</dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>Specify a port number for 'inet_socket' method</dd> 
<dt><b>-t</b>, <b>--timeout</b></dt> 
<dd>Set time in seconds for the server to wait before it shuts down, if it has no clients connected. Setting to 0 disables such shutdown</dd> 
<dt><b>-P</b>, <b>--pid-file</b></dt> 
<dd>Set path to pid file</dd> 
<dt><b>-C</b>, <b>--config-dir</b></dt> 
<dd>Set path to configuration</dd> 
<dt><b>-m</b>, <b>--module-dir</b></dt> 
<dd>Set path to modules</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Report version of this program</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Output debugging information into <i>$TMPDIR/speechd-debug</i> if TMPDIR is exported, otherwise to <i>/tmp/speechd-debug</i></dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this info</dd>
</dl>
<p>Please report bugs to speechd-discuss@nongnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2012 Brailcom, o.p.s. <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. Please see COPYING for more details.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>speech-dispatcher</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>speech-dispatcher</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info speech-dispatcher</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
