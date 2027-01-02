---
title: "vipl(1)"
name: "vipl"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vipl/"
description: "vipl – edit mpd playlist"
---

<p>vipl – edit mpd playlist</p> <h2>SYNOPSIS</h2>
<pre><code>vipl [host]</code></pre><h2>DESCRIPTION</h2>
<p>vipl allows editing the mpd playlist using your text editor. The current playlist will be brought up in the editor. Delete or rearrange songs as desired using the editor.</p>
<p>You can also enter the name of a playlist, or part of the name of an album, artist, or song. Matching items will be added to the playlist. Streaming urls can also be entered.</p>
<p>(If the perl String::Approx module is available, it will be used to handle typos, etc in the names you enter.)</p>
<p>The currently playing song is marked with a &quot;&gt;&quot; at the front. To change which song is playing, just move the &quot;&gt;&quot; to a different song.</p>
<p>If the hostname is omitted, the MPD_HOST environment variable will be used.</p> <h2>AUTHOR</h2>
<p>Copyright 2008 by Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL.</p>
