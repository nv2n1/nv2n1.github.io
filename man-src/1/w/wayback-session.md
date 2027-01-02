---
title: "wayback-session(1)"
name: "wayback-session"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wayback-session/"
description: "wayback-session – session launcher for Xwayback(1)"
---

<p>wayback-session – session launcher for <b>Xwayback</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>wayback-session -sesscmd sessioncmd args</code></pre><h2>DESCRIPTION</h2>
<p><b>wayback-session</b> is a session launcher using <b>Xwayback</b>(1). Its behaviour is similiar to that of <b><a href="/docs/linux/man/1-startx/">startx</a></b>(1), and the same xinitrc files are used.</p> <h2>OPTIONS</h2>
<p><b>wayback-session</b> optionally takes the command to launch a session. If no command is specified it will try to launch ~/.xinitrc. If ~/.xinitrc is not found, it will launch /etc/X11/xinit/xinitrc.</p>

<p><b>-help</b></p><p>Show help page</p>
<p><b>-sesscmd</b></p>
<p>Path to session command</p>
<p><b>-version</b>, <b>-showconfig</b></p>
<p>Show wayback-session version</p> <h2>ENVVARS</h2>
<p><b>XWAYBACK_PATH</b></p><p>Path to Xwayback</p> <p>For other supported environment variables, see <b>Xwayback</b>(1) (section <b>ENVVARS</b>).</p> <h2>FUTURE DIRECTIONS</h2>
<p>This command will be deprecated and replaced by <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1) in the future.</p> <h2>LICENSE</h2>
<p>MIT</p> <h2>SEE ALSO</h2>
<p><b>Xwayback</b>(1), <b><a href="/docs/linux/man/1-startx/">startx</a></b>(1), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1)</p>
