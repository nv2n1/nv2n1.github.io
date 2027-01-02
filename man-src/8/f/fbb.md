---
title: "fbb(8)"
name: "fbb"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fbb/"
description: "fbb – Script to start the fbb daemon"
---

<p>fbb – Script to start the fbb daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>fbb [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script is used to start the daemon. It will ask you for configuration details (CALL, SSID, QRA, etc.) and port entries when the configuration file for fbb (/etc/ax25/fbb.conf) does not exist. If a configuration file is present the daemon will be started.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Runs fbb in foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Help information (only displayed when a valid configuration is present).</dd> 
<dt><b>-l &lt;logfile&gt;</b></dt> 
<dd>Log debug info to logfile.</dd> 
<dt><b>-s</b></dt> 
<dd>Run fbb silently.</dd> 
<dt>Any other flags will be passed to the daemon.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Joop Stakenborg &lt;pa3aba@debian.org&gt;.</p>
