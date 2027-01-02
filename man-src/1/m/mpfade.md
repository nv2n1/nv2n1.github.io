---
title: "mpfade(1)"
name: "mpfade"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpfade/"
description: "mpfade – fade mpd volume in or out"
---

<p>mpfade – fade mpd volume in or out</p> <h2>SYNOPSIS</h2>
<pre><code>mpfade [minutes] [max|min] [host]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpfade</b> behaves differently depending on whether mpd is playing or not.</p>
<p>If mpd is not playing (or is paused), it starts it playing at a low volume, and gradually cranks the volume up to the specified <b>max</b> value (default 50) over the specified number of minutes (default 10).</p>
<p>If mpd is already playing, it works in reverse, reducing the volume over time until it's a the specified <b>min</b> (defaults to a tenth of what it was at the start). Then it stops playing.</p>
<p><b>mpfade</b> tries to interact well with manual volume changes you make. If the volume is fading up, and you change the volume manually, it stops. This is intended to be useful when used as an alarm clock. If the volume is fading down, changes you make to the volume will be noticed, and the fade down will continue from that point.</p>
<p>The <b>minutes</b> value can be a floating point value. If the hostname is omitted, the MPD_HOST environment variable will be used.</p> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
