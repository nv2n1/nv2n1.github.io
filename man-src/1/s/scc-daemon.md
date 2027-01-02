---
title: "scc-daemon(1)"
name: "scc-daemon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scc-daemon/"
description: "scc-daemon – input device daemon for sc-controller"
---

<p>scc-daemon – input device daemon for sc-controller</p> <h2>SYNOPSIS</h2>
<pre><code>scc-daemon [--alone] [--once] [--foreground] [profile ...] {start|stop|restart|debug}</code></pre><h2>DESCRIPTION</h2>
<p><b>scc-daemon</b> is the background daemon that handles input device communication for sc-controller.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--alone</b></dt> 
<dd>Prevent scc-daemon from launching osd-daemon and autoswitch-daemon.</dd> 
<dt><b>--once</b></dt> 
<dd>Use with 'stop' to send single SIGTERM without waiting for daemon to exit.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Run scc-daemon in foreground.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sc-controller</b>(1), <b>scc</b>(1)</p>
