---
title: "borg2-common(1)"
name: "borg2-common"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-common/"
description: "borg-common – Common options of Borg commands"
---

<p>borg-common - Common options of Borg commands</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--critical</b></dt> 
<dd>work on log level CRITICAL</dd> 
<dt><b>--error</b></dt> 
<dd>work on log level ERROR</dd> 
<dt><b>--warning</b></dt> 
<dd>work on log level WARNING (default)</dd> 
<dt><b>--info<b>,</b><b> -v</b><b>,</b><b> --verbose</b></b></dt> 
<dd>work on log level INFO</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug output, work on log level DEBUG</dd> 
<dt><b>--debug-topic</b><i> TOPIC</i></dt> 
<dd>enable TOPIC debugging (can be specified multiple times). The logger path is borg.debug.&lt;TOPIC&gt; if TOPIC is not fully qualified.</dd> 
<dt><b>-p<b>,</b><b> --progress</b></b></dt> 
<dd>show progress information</dd> 
<dt><b>--log-json</b></dt> 
<dd>Output one JSON object per log line instead of formatted text.</dd> 
<dt><b>--lock-wait</b><i> SECONDS</i></dt> 
<dd>wait at most SECONDS for acquiring a repository/cache lock (default: 10).</dd> 
<dt><b>--show-version</b></dt> 
<dd>show/log the borg version</dd> 
<dt><b>--show-rc</b></dt> 
<dd>show/log the return code (rc)</dd> 
<dt><b>--umask</b><i> M</i></dt> 
<dd>set umask to M (local only, default: 0077)</dd> 
<dt><b>-r</b><i> REPO,<b></b></i><b><b> --repo</b></b><i><b> REPO</b></i></dt> 
<dd>repository to use</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
