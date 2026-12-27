---
title: "ha_logd(8)"
name: "ha_logd"
section: "8"
letter: "h"
url: "/docs/linux/man/8-ha_logd/"
description: "ha_logd – Logging Daemon for High-Availability Linux"
---

<p>ha_logd – Logging Daemon for High-Availability Linux</p> <h2>SYNOPSIS</h2>
<pre><code>ha_logd [-s] [-k] [-d] [-h] [-c file]</code></pre><h2>DESCRIPTION</h2>
<p><b>ha_logd</b> is a logging daemon for Linux-HA. It receives messages from a local domain socket /var/lib/heartbeat/log_daemon, and writes them to appropriate files and syslog if enabled. The reason for utilizing this logging daemon is that occasionally Heartbeat suffers from disk I/O delays. By sending log messages to a logging daemon, heartbeat can avoid such I/O delays.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-s</b></p>
<p>Show <b>ha_logd</b> status (either running or stopped)</p>
<p><b>-k</b></p>
<p>Stop (kill) the daemon</p>
<p><b>-d</b></p>
<p>Daemonize (without this option, <b>ha_logd</b> will run in the foreground)</p>
<p><b>-h</b></p>
<p>Show a brief usage message</p>
<p><b>-c</b> <i>file</i></p>
<p>Configuration file. You may configure a regular log file, debug log file, log facility, and entity. For details, see the example ha_logd.cf file found in the documentation.</p> <h2>FILES</h2>
<p>•/run/ha_logd.pid – PID file</p>

<p>•ha_logd.cf – example configuration file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/1-ha_logger/">ha_logger</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>ha_logd</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>ha_logd</p>
<p><b>Marowsky-Bree Lars</b> &lt;lmb@suse.de&gt;</p>
<p>ha_logd</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
