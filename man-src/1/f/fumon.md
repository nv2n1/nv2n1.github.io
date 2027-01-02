---
title: "fumon(1)"
name: "fumon"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fumon/"
description: "FUMon – Failed Units Monitor."
---

<p><b>FUMon</b> - Failed Units Monitor.</p> <h2>SYNOPSIS</h2>
<pre><code>fumon</code></pre><h2>DESCRIPTION</h2>
<p>Watches for user units entering failed state, sends notifications via <b>notify-send</b>.</p>
<p>Service is managed by user unit <b>fumon.service</b>, wanted by <b>graphical-session.target</b>.</p>
<p>If it is not enabled by default, enable and start it with:</p>

<p><b>systemctl --user enable --now fumon.service</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b><a href="/docs/linux/man/1-notify-send/">notify-send</a></b>(1), <b>uwsm</b>(1)</p>
