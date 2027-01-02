---
title: "mpgenplaylists(1)"
name: "mpgenplaylists"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpgenplaylists/"
description: "mpgenplaylists – generate mpd playlists for each subdirectory of music"
---

<p>mpgenplaylists – generate mpd playlists for each subdirectory of music</p> <h2>SYNOPSIS</h2>
<pre><code>mpgenplaylists</code></pre><h2>DESCRIPTION</h2>
<p><b>mpgenplaylists</b> generates mpd playlists.</p>
<p>It reads your ~/.mpdconf or /etc/mpd.conf to figure out where mpd keeps its music directory and playlist directory.</p>
<p>For each subdirectory of the music directory, a playlist is generated in the playlist directory. The playlists created by this tool always start with a space to avoid conflicts with your manually created playlists.</p>
<p>So if you keep your sound in Artist/Album/ directories, you'll get playlists named like &quot; Artist - Album&quot;, and also playlists named just &quot; Artist&quot; that contain all music by that artist. An &quot; all&quot; playlist is also created, that contains all your music.</p>
<p>Each time it's run it updates the playlists, and removes any obsolete ones that it created before.</p> <h2>LIMITATIONS</h2>
<p>It does not currently sort songs in an album by track number, but instead sorts by filename.</p> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
