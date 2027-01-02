---
title: "rplay.conf(5)"
name: "rplay-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rplay-conf/"
description: "rplay.conf – rplay sound database"
---

<p>rplay.conf – rplay sound database</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/local/etc/rplay.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rplay.conf</i> file contains a list of sound files that are available locally to <i>rplayd.</i> Each line must contain the complete pathname of one sound file. rplayd can be forced to re-read this file using the <i>rplay --reset</i> command.</p> <h2>EXAMPLE</h2>
<p>/usr/local/lib/sounds/bark.au <br/> /usr/local/lib/sounds/bogus.au <br/> /usr/local/lib/sounds/Puke.au</p> <h2>FILES</h2>
<p><b>/usr/local/etc/rplay.conf</b></p> <h2>SEE ALSO</h2>
<p><b>rplayd</b>(8) <b>rplay</b>(1)</p> <h2>BUGS</h2>
<p>The name of this file should really be rplay.sounds, but it's not.</p>
