---
title: "ha_logger(8)"
name: "ha_logger"
section: "8"
letter: "h"
url: "/docs/linux/man/8-ha_logger/"
description: "ha_logger – Log a message to files and/or syslog through the HA Logging Daemon"
---

<p>ha_logger – Log a message to files and/or syslog through the HA Logging Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ha_logger [-D [ha-log] | [ha-debug]] [-t tag] message...</code></pre><h2>DESCRIPTION</h2>
<p><b>ha_logger</b> is used to log a message to files/syslog through the HA Logging Daemon.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-D</b> ha-log|ha-debug</p>
<p>Log the message to different files. ha-log will log the message to the log file and the debug file, while ha-debug will log the message to the debug file only.</p>
<p><b>-t</b> <i>tag</i></p>
<p>Mark every line in the log with the specified <i>tag</i>.</p>
<p><i>message</i></p>
<p>The message that should be logged.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/8-ha_logd/">ha_logd</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>ha_logd</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>ha_logd</p>
<p><b>Marowsky-Bree Lars</b> &lt;lmb@suse.de&gt;</p>
<p>ha_logd</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
