---
title: "apphbd(8)"
name: "apphbd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apphbd/"
description: "apphbd – Application Heartbeat Monitor for High-Availability Linux"
---

<p>apphbd – Application Heartbeat Monitor for High-Availability Linux</p> <h2>SYNOPSIS</h2>
<pre><code>apphbd [-srkdh] [-c file]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Warning</b>
</p><p><b>apphbd</b> is deprecated; its use is strongly discouraged. The functionality provided by <b>apphbd</b> has been replaced by resource-level monitoring in Pacemaker.</p>
 <p><b>/usr/libexec/heartbeat/apphbd</b> is a basic application heartbeat monitor daemon for Linux-HA. A group of Application Heartbeat APIs are defined for this heartbeat monitoring service. Applications may register with the daemon in order to be monitored. If an application fails to send a heartbeat within the specified interval, the daemon will log an event.</p>
<p>apphbd may use a watchdog timer to monitor itself.</p>
<p>apphbd extends its functionality by using plugins. A plugin, recmgr notifies the recovery manager daemon if certain events occur (e.g. an application fails to heartbeat).</p>
<p>The Recovery Manager daemon (<b>/usr/libexec/heartbeat/recoverymgrd</b>) receives notification from the recmgr plugin, then it tries to execute recovery scripts as configured. See the <b>recoverymgrd</b> default configuration file, recoverymgrd.conf for details.</p>
<p><b>recoverymgrd</b> registers itself with <b>apphbd</b> as a client application. <b>apphbd</b> should be started first with the recmgr plugin loaded. Then, recoverymgrd should be configured and started</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-s</b></p>
<p>Show the status of apphbd, running or stopped.</p>
<p><b>-k</b></p>
<p>Stop (kill) the daemon.</p>
<p><b>-r</b></p>
<p>Restart the daemon. <b>apphbd</b> will reload its configuration file when restarted.</p>
<p><b>-d</b> <i>level</i></p>
<p>Set the debug level.</p>
<p><b>-h</b></p>
<p>Show a brief usage message.</p>
<p><b>-c</b> <i>file</i></p>
<p>Set an alternate configuration file. The default configuration file is ./apphbd.cf. For details on the file format and supported options, refer to the example apphbd.cf file found in the documentation directory.</p> <h2>FILES</h2>
<p>•/run/apphbd.pid – default PID file</p>

<p>•apphbd.cf – Default configuration file for <b>apphbd</b>. <b>apphbd</b> searches the file in its working directory.</p>

<p>•recoverymgrd.conf – default configuration file for recoverymgrd. recoverymgrd searches the file in its working directory. An alternative configuration file may be specified on the command line.</p>

<p>•/usr/lib/heartbeat/plugins/AppHBNotification – directory containing plugins for <b>apphbd</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>apphbd</p>
<p><b>Andrea Brugger</b> &lt;andrea.l.brugger@intel.com&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
