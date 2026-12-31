---
title: "telepathy-idle(8)"
name: "telepathy-idle"
section: "8"
letter: "t"
url: "/docs/linux/man/8-telepathy-idle/"
description: "telepathy-idle – Telepathy connection manager for IRC"
---

<p>telepathy-idle – Telepathy connection manager for IRC</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/telepathy/telepathy-idle</code></pre><h2>DESCRIPTION</h2>
<p>Idle implements the Telepathy D-Bus specification for Internet Relay Chat, allowing Telepathy clients like <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1) to connect to IRC servers.</p>
<p>It is a D-Bus service which runs on the session bus, and should usually be started automatically by D-Bus activation. However, it might be useful to start it manually for debugging.</p> <h2>OPTIONS</h2>
<p>There are no command-line options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>IDLE_LOGFILE</b>=<i>filename</i></dt> 
<dd>If set, debug output will go to the given file rather than to stderr. If <b>+</b> is prepended to the <i>filename</i> (e.g. <b>IDLE_LOGFILE=+idle.log</b>), debug output will be appended to the file; otherwise, any existing file will be replaced.</dd> 
<dt><b>IDLE_DEBUG</b>=<i>type</i></dt> 
<dd>May be set to &quot;all&quot; for full debug output, or various undocumented options (which may change from release to release) to filter the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>http://telepathy.freedesktop.org/</i>, <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1)</p>
