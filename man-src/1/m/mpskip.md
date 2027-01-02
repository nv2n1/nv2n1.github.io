---
title: "mpskip(1)"
name: "mpskip"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpskip/"
description: "mpskip – emulate a skipping record"
---

<p>mpskip – emulate a skipping record</p> <h2>SYNOPSIS</h2>
<pre><code>mpskip [num_skips] [duration] [skippos] [host]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpskip</b> makes mpd emulate a skipping record.</p>
<p>If <b>num_skips</b> is not specified (or is 0), it will skip forever (or until someone manually seeks past the &quot;bad&quot; part of the song, or changes songs).</p>
<p>The <b>duration</b> is how long the skip should be, in seconds. Floating point values can be used.</p>
<p>The <b>skippos</b> is the number of seconds into the song to place the skip point. Default is the current play position.</p>
<p>If the hostname is omitted, the MPD_HOST environment variable will be used.</p> <h2>LIMITATIONS</h2>
<p>Doesn't insert the pop you hear on a real record player when the needle skips.</p>
<p>If run against a remote host, it may not skip at exactly the same place each time due to network issues.</p> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
