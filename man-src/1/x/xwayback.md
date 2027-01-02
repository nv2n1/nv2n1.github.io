---
title: "Xwayback(1)"
name: "xwayback"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwayback/"
description: "Xwayback – experimental X11 compatibility layer"
---

<p>Xwayback – experimental X11 compatibility layer</p> <h2>SYNOPSIS</h2>
<pre><code>Xwayback :display args</code></pre><h2>DESCRIPTION</h2>
<p><b>Xwayback</b> is a stub X server that uses a wayland compositor to launch Xwayland.</p> <h2>OPTIONS</h2>
<p><b>Xwayback</b> accepts all flags <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1) accepts. However, some options are stubs.</p>
<p>Additionally, <b>Xwayback</b> supports the following:</p>

<p><b>-help</b></p><p>Show help page</p>
<p><b>-version</b>, <b>-showconfig</b></p>
<p>Show Xwayback version</p> <h2>ENVVARS</h2>
<p><b>WAYBACK_COMPOSITOR_PATH</b></p><p>Path to wayback-compositor</p>
<p><b>XWAYLAND_PATH</b></p>
<p>Path to Xwayland</p>
<p><b>WAYBACK_OUTPUT</b></p>
<p>The output to use, either in the format &quot;&lt;Make&gt; &lt;model&gt;&quot; or the display ID (i.e. &quot;eDP-1&quot;)</p> <h2>LICENSE</h2>
<p>MIT</p> <h2>SEE ALSO</h2>
<p><b>wayback-session</b>(1), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/1-xwayland/">Xwayland</a></b>(1)</p>
