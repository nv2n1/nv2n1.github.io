---
title: "cxl-monitor(1)"
name: "cxl-monitor"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-monitor/"
description: "cxl-monitor – Monitor the CXL trace events"
---

<p>cxl-monitor – Monitor the CXL trace events</p> <h2>SYNOPSIS</h2>
<pre><code>cxl monitor [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>cxl-monitor is used for monitoring the CXL trace events emitted by the kernel and convert them to json objects and dumping the json format notifications to standard output or a logfile.</p> <h2>EXAMPLES</h2>
<p>Run a monitor as a daemon to monitor events and output to a log file.</p>

<pre>cxl monitor --daemon --log=/var/log/cxl-monitor.log</pre>
<p>Run a monitor as a one-shot command and output the notifications to stdio.</p>

<pre>cxl monitor</pre>
<p>Run a monitor daemon as a system service</p>

<pre>systemctl start cxl-monitor.service</pre> <h2>OPTIONS</h2>
<p>-l, --log=</p>
<p>Send log messages to the specified destination.</p>
<p>•&quot;&lt;file&gt;&quot;: Send log messages to specified &lt;file&gt;.</p>

<p>•&quot;standard&quot;: Send messages to standard output.</p> <p>The default log destination is <i>/var/log/cxl-monitor.log</i> if &quot;--daemon&quot; is specified, otherwise <i>standard</i>. Note that standard and relative path for &lt;file&gt; will not work if &quot;--daemon&quot; is specified.</p>
<p>--daemon</p>
<p>Run a monitor as a daemon.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p>
<p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1)</p>
