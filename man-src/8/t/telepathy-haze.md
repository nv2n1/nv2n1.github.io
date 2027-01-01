---
title: "telepathy-haze(8)"
name: "telepathy-haze"
section: "8"
letter: "t"
url: "/docs/linux/man/8-telepathy-haze/"
description: "telepathy-haze – Telepathy connection manager using libpurple"
---

<p>telepathy-haze – Telepathy connection manager using libpurple</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/telepathy/telepathy-haze</code></pre><h2>DESCRIPTION</h2>
<p>Haze implements the Telepathy D-Bus specification using libpurple, allowing Telepathy clients like <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1) to connect to any protocol supported by <b><a href="/docs/linux/man/1-pidgin/">pidgin</a></b>(1).</p>
<p>It is a D-Bus service which runs on the session bus, and should usually be started automatically by D-Bus activation. However, it might be useful to start it manually for debugging.</p> <h2>OPTIONS</h2>
<p>There are no command-line options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HAZE_DEBUG</b>=<i>type</i></dt> 
<dd>May be set to &quot;all&quot; for full debug output, or various undocumented options (which may change from release to release) to filter the output.</dd> 
<dt><b>HAZE_PERSIST</b>=1</dt> 
<dd>If set, Haze will not automatically close itself after five seconds without any connections.</dd> 
<dt><b>HAZE_LOGFILE</b>=<i>filename</i></dt> 
<dd>If set, all debugging output will be written to <i>filename</i> rather than to the terminal.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>http://telepathy.freedesktop.org/</i>, <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1), <b><a href="/docs/linux/man/1-pidgin/">pidgin</a></b>(1)</p>
