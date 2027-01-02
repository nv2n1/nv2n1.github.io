---
title: "x2goagent(1)"
name: "x2goagent"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x2goagent/"
description: "x2goagent – X2Go Agent."
---

<p>x2goagent – X2Go Agent.</p> <h2>SYNOPSIS</h2>
<pre><code>x2goagent [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goagent</b> is a wrapper around nxagent. The nxagent Xserver is an Xnest-like X server for remote application/desktop access.</p>
<p><b>x2goagent</b> implements a very efficient compression of the X11 protocol.</p>
<p>This increases performance when using X applications over high latency and low bandwidth networks, while providing a local (LAN-like) usage experience even if connecting from off-site locations (via cable modem or GSM).</p>
<p><b>x2goagent</b> is not designed to be used as a standalone application. It has to be launched on the server side by the X2Go server software.</p>
<p>Available clients are <b>x2goclient</b>, <b>pyhoca-gui</b> and <b>pyhoca-gui</b> (using the Python X2Go API).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Lists all others options that are not listed here.  </dd>
</dl> <h2>FURTHER READINGS</h2>
<p>Information on X2Go: https://wiki.x2go.org</p>
<p>Information on NX: https://github.com/ArcticaProject/nx-libs</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
