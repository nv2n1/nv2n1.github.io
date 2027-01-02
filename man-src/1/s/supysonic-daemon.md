---
title: "supysonic-daemon(1)"
name: "supysonic-daemon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supysonic-daemon/"
description: "supysonic-daemon – Supysonic background daemon"
---

<p>supysonic-daemon – Supysonic background daemon</p> <h2>SYNOPSIS</h2>
<pre><code>supysonic-daemon</code></pre><h2>DESCRIPTION</h2>
<p><b>supysonic-daemon</b> is an optional non-exiting process made to be ran in the background to manage background scans, library changes detection and the jukebox mode (audio played on the server hardware).</p>
<p>If <b>supysonic-daemon</b> is running when you start a manual scan using <b>supysonic-cli</b>, the scan will be run by the daemon process in the background instead of running in the foreground. This daemon also enables the web UI scan feature.</p>
<p>With proper configuration, <b>supysonic-daemon</b> also allows authorized users to play audio on the machine's hardware, using their client as a remote control.</p> <h2>BUGS</h2>
<p>Bugs can be reported to your distribution's bug tracker or upstream at <i>https://github.com/spl0k/supysonic/issues</i>.</p> <h2>SEE ALSO</h2>
<p><b>supysonic-cli (1)</b></p> <h2>AUTHOR</h2>
<p>Louis-Philippe Véronneau, Alban Féron</p> <h2>COPYRIGHT</h2>
<p>2013-2023, Alban Féron</p>
