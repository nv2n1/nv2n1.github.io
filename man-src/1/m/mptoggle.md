---
title: "mptoggle(1)"
name: "mptoggle"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mptoggle/"
description: "mptoggle – single button control for mpd"
---

<p>mptoggle – single button control for mpd</p> <h2>SYNOPSIS</h2>
<pre><code>mptoggle [host] [playlist ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mptoggle</b> allows mpd to be controlled by a single physical button. It was designed for a linksys nslu2 running mpd, for which the only available physical control is a power button that can be remapped to run an arbitrary program.</p>
<p><b>mptoggle</b> toggles playback each time it's run. So press the button once to start, and a second time to stop. Each time it starts playing. By default it selects a new different playlist, at random, to play. If playlist names are specified at the command line, it will choose between those at random.</p>
<p>Example of how to make the nslu2's power button run mptoggle, in /etc/inittab:</p>

<pre>        ca:12345:ctrlaltdel:/usr/bin/mptoggle localhost
</pre> <h2>SEE ALSO</h2>
<p><b>mprompt</b>(1) <b><a href="/docs/linux/man/1-mpd/">mpd</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
