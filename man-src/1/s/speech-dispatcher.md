---

title: "speech-dispatcher(1)"
name: "speech-dispatcher"
section: "1"
letter: "s"
url: "/docs/linux/man/1-speech-dispatcher/"
description: "speech-dispatcher – speech synthesis daemon"
---

<p> speech-dispatcher &#8211; speech synthesis daemon </p>
<h2>SYNOPSIS</h2>
<p> <code>speech-dispatcher</code> [<i>-{d|s}</i>] [<i>-l {1|2|3|4|5}</i>] [<i>-c com_method</i>] [<i>-S socket_path</i>] [<i>-p port</i>] [<i>-t timeout</i>] <i>| </i>[<i>-v</i>] <i>| </i>[<i>-h</i>]</p>
<h2>DESCRIPTION</h2>
<p> Speech Dispatcher <code>&#8212;</code> Common interface for Speech Synthesis (GNU GPL)</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-d</code>, <code>--run-daemon</code></dt>
<dd> Run as a daemon</dd>
<dt><code>-s</code>, <code>--run-single</code></dt>
<dd> Run as single application</dd>
<dt><code>-a</code>, <code>--spawn</code></dt>
<dd> Start only if autospawn is not disabled</dd>
<dt><code>-l</code>, <code>--log-level</code></dt>
<dd> Set log level (between 1 and 5)</dd>
<dt><code>-L</code>, <code>--log-dir</code></dt>
<dd> Set path to logging</dd>
<dt><code>-c</code>, <code>--communication-method</code></dt>
<dd> Communication method to use (&#8216;unix_socket&#8217; or &#8216;inet_socket&#8217;)</dd>
<dt><code>-S</code>, <code>--socket-path</code></dt>
<dd> Socket path to use for &#8216;unix_socket&#8217; method (filesystem path or &#8216;default&#8217;)</dd>
<dt><code>-p</code>, <code>--port</code></dt>
<dd> Specify a port number for &#8216;inet_socket&#8217; method</dd>
<dt><code>-t</code>, <code>--timeout</code></dt>
<dd> Set time in seconds for the server to wait before it shuts down, if it has no clients connected. Setting to 0 disables such shutdown</dd>
<dt><code>-P</code>, <code>--pid-file</code></dt>
<dd> Set path to pid file</dd>
<dt><code>-C</code>, <code>--config-dir</code></dt>
<dd> Set path to configuration</dd>
<dt><code>-m</code>, <code>--module-dir</code></dt>
<dd> Set path to modules</dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> Report version of this program</dd>
<dt><code>-D</code>, <code>--debug</code></dt>
<dd> Output debugging information into <i>$TMPDIR/speechd-debug</i> if TMPDIR is exported, otherwise to <i>/tmp/speechd-debug</i></dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Print this info</dd></dl>
<p> Please report bugs to speechd-discuss [at] nongnu.org</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2002-2012 Brailcom, o.p.s.<br/>
 This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. Please see COPYING for more details.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>speech-dispatcher</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>speech-dispatcher</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info speech-dispatcher</code></dd></dl>
<p> should give you access to the complete manual. </p>
