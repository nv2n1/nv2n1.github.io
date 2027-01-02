---
title: "logfetch(1)"
name: "logfetch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logfetch/"
description: "logfetch – Xymon client data collector"
---

<p>logfetch – Xymon client data collector</p> <h2>SYNOPSIS</h2>
<pre><code>logfetch [options] CONFIGFILE STATUSFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>logfetch</b> is part of the Xymon client. It is responsible for collecting data from logfiles, and other file-related data, which is then sent to the Xymon server for analysis.</p>
<p>logfetch uses a configuration file, which is automatically retrieved from the Xymon server. There is no configuration done locally. The configuration file is usually stored in the <b>$XYMONHOME/tmp/logfetch.cfg</b> file, but editing this file has no effect since it is re-written with data from the Xymon server each time the client runs.</p>
<p>logfetch stores information about what parts of the monitored logfiles have been processed already in the <b>$XYMONHOME/tmp/logfetch.status</b> file. This file is an internal file used by logfetch, and should not be edited. If deleted, it will be re-created automatically.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--debug[=stderr]</dt> 
<dd>Enables debug mode. Note that when run by the xymonclient, debug output may be written into the client data report, which can cause false positives and other unintended side effects. Use '=stderr' to cause the output to be written to stderr instead.  </dd> 
<dt>--noexec</dt> 
<dd>The client-local.cfg(5) section for this host, class, or OS is automatically retrieved from the server during client submission. Logfetch can be requested to execute arbitrary commands to generate a list of log files to examine dynamically, but this can present a security risk in some environments. Set this option to prevent logfetch from executing requested commands   </dd>
</dl> <h2>SECURITY</h2>
<p>logfetch needs read access to the logfiles it should monitor. If you configure monitoring of files or directories through the &quot;file:&quot; and &quot;dir:&quot; entries in <i>client-local.cfg(5)</i> then logfetch will require at least read-access to the directory where the file is located. If you request checksum calculation for a file, then it must be readable by the Xymon client user.</p>
<p>Do <b>NOT</b> install logfetch as suid-root. There is no way that logfetch can check whether the configuration file it uses has been tampered with, so installing logfetch with suid-root privileges could allow an attacker to read any file on the system by using a hand-crafted configuration file. In fact, logfetch will attempt to remove its own suid-root setup if it detects that it has been installed suid-root.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>DU</dt> 
<dd>Command used to collect information about the size of directories. By default, this is the command <b>du -k</b>. If the local du-command on the client does not recognize the &quot;-k&quot; option, you should set the DU environment variable in the <b>$XYMONHOME/etc/xymonclient.cfg</b> file to a command that does report directory sizes in kilobytes.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/tmp/logfetch.cfg</dt> 
 
<dt>$XYMONHOME/tmp/logfetch.status</dt> 

</dl> <h2>SEE ALSO</h2>
<p>xymon(7), analysis.cfg(5), client-local.cfg(5)</p>
