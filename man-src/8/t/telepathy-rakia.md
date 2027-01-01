---
title: "telepathy-rakia(8)"
name: "telepathy-rakia"
section: "8"
letter: "t"
url: "/docs/linux/man/8-telepathy-rakia/"
description: "telepathy-rakia – Telepathy connection manager for SIP"
---

<p>telepathy-rakia – Telepathy connection manager for SIP</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/telepathy/telepathy-rakia</code></pre><h2>DESCRIPTION</h2>
<p><b>telepathy-rakia</b> implements the Telepathy D-Bus specification for the Session Initiation Protocol, allowing Telepathy clients like <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1) to connect to Voice over IP providers that implement SIP.</p>
<p>It is a D-Bus service which runs on the session bus, and should usually be started automatically by D-Bus activation. However, it might be useful to start it manually for debugging.</p> <h2>OPTIONS</h2>
<p>There are no command-line options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RAKIA_DEBUG</b>=<i>type</i></dt> 
<dd>May be set to &quot;all&quot; for full debug output, or various undocumented options (which may change from release to release) to filter the output.</dd> 
<dt><b>RAKIA_LOGFILE</b>=<i>filename</i></dt> 
<dd>May be set to the name of a file to overwrite with log messages. The filename may be prefixed with <b>+</b> to append messages to an existing file instead of overwriting it.</dd> 
<dt><b>RAKIA_PERSIST</b></dt> 
<dd>May be set to any value to avoid telepathy-rakia's usual automatic exit when there have been no connections for a few seconds.</dd> 
<dt><b>TPORT_LOG</b></dt> 
<dd>May be set to any value to print all parsed SIP messages at the transport layer (this functionality is provided by the underlying Sofia-SIP library, which also offers various more specialized debugging options).</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>http://telepathy.freedesktop.org/</i>, <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1)</p>
