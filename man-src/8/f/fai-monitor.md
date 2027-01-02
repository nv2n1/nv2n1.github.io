---
title: "fai-monitor(8)"
name: "fai-monitor"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-monitor/"
description: "fai-monitor – fai monitor daemon"
---

<p>fai-monitor – fai monitor daemon</p> <h2>SYNOPSIS</h2>
<pre><code>fai-monitor</code></pre><h2>DESCRIPTION</h2>
<p><b>fai-monitor</b> receives messages from all install clients on port 4711 and prints them to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p port</b></dt> 
<dd>Define port to listen on. Default is port 4711.</dd> 
<dt><b>-b </b></dt> 
<dd>Call fai-chboot for the install client if the task install was finished properly. Default is not to call fai-chboot.</dd> 
<dt><b>-i</b></dt> 
<dd>Use IP address of connecting host when calling fai-chboot. This can only be used if the host has the same IP while installing as when running.</dd> 
<dt><b>-l FILE</b></dt> 
<dd>Logfile. Default is standard out in non-daemon mode and &quot;/var/log/fai-monitor.log&quot; in daemon mode.</dd> 
<dt><b>-t TIMEOUT</b></dt> 
<dd>Timeout for bad clients. 0 to disable.</dd> 
<dt><b>-d</b></dt> 
<dd>Daemon mode.</dd> 
<dt><b>-P FILE</b></dt> 
<dd>PID-file. Default is &quot;/var/run/fai-monitor.pid&quot;. Used only if starting in daemon mode.</dd> 
<dt><b>-T</b></dt> 
<dd>Print timestamps in the log.</dd> 
<dt><b>-f FORMAT</b></dt> 
<dd>Use strftime(FORMAT) for timestamp formatting.</dd> 
<dt><b>-Z</b></dt> 
<dd>Use gmtime/UTC instead of local time.</dd>
</dl> <h2>NOTES</h2>
<p>Normally, the output will be piped to fai-monitor-gui, a GUI which displays all information.</p>
<p>fai-monitor reads variables from /var/log/fai/variables (key=value pair format) and replies to request from clients if they have the format: VARIABLE &lt;VARNAME&gt;. For e.g. if the clients sends &quot;VARIABLE FAI_VERSION&quot;, fai-monitor will reply with OK and the value of this variable (e.g. &quot;OK 4.5.6&quot;) if this variable is defined, otherwise it will reply with UNKNOWN and repeats the VARNAME (e.g. &quot;UNKNOWN FAI_VERSION&quot;).</p> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-monitor. The FAI homepage is https://fai-project.org.</p> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
