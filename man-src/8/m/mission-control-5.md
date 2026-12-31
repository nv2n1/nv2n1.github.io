---
title: "mission-control-5(8)"
name: "mission-control-5"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mission-control-5/"
description: "mission-control-5 – Telepathy account manager/chanel dispatcher"
---

<p>mission-control-5 – Telepathy account manager/chanel dispatcher</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/telepathy/mission-control-5</code></pre><h2>DESCRIPTION</h2>
<p>Mission Control 5 implements the AccountManager and ChannelDispatcher services described in the Telepathy D-Bus specification, allowing clients like <b><a href="/docs/linux/man/1-empathy/">empathy</a></b>(1) to store account details, connect to accounts, request communication channels, and have channels dispatched to them.</p>
<p>It is a D-Bus service which runs on the session bus, and should usually be started automatically by D-Bus activation. However, it might be useful to start it manually for debugging.</p> <h2>OPTIONS</h2>
<p>There are no command-line options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MC_DEBUG=all</b> or <b>MC_DEBUG=</b><i>category</i>[<b>,</b><i>category</i>...]</dt> 
<dd>May be set to &quot;all&quot; for full debug output from Mission Control and telepathy-glib, or various undocumented category names (which may change from release to release) to filter the output. See Mission Control and telepathy-glib source code for the available categories.</dd> 
<dt><b>MC_DEBUG=</b><i>level</i></dt> 
<dd>Set a numeric debug level for Mission Control itself (but not telepathy-glib). Level 0 logs nothing, level 1 logs most messages, and level 2 logs all messages.</dd> 
<dt><b>MC_TP_DEBUG</b>=<i>type</i></dt> 
<dd>May be set to &quot;all&quot; for full debug output from telepathy-glib, or various undocumented options (which may change from telepathy-glib release to release) to filter the output. See telepathy-glib source code for the available options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>http://telepathy.freedesktop.org/</i></p>
