---
title: "mpstore(1)"
name: "mpstore"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpstore/"
description: "mpstore – store and transfer mpd state between daemons"
---

<p>mpstore – store and transfer mpd state between daemons</p> <h2>SYNOPSIS</h2>
<p>mpstore [host] &gt; file</p><p>mpload [host] &lt; file</p><p>mpcp [src] dest</p><p>mpmv [src] dest</p><p>mpswap [A] B</p><h2>DESCRIPTION</h2>
<p>These commands allow saving, loading, and transferring state between mpd daemons running on different hosts.</p>
<p><b>mpstore</b> dumps a daemon's state to stdout.</p>
<p><b>mpload</b> loads a state dump from stdin and sends it to a daemon.</p>
<p><b>mpcp</b> copies the state from the src daemon to the dest daemon, causing it to begin to play the same song as the src daemon, at the same position.</p>
<p><b>mpmv</b> moves the state, so the dest daemon is left playing what the src daemon was playing, and the src daemon is paused.</p>
<p><b>mpswap</b> exchanges the state of daemons A and B, swapping what they're playing.</p>
<p>The first hostname passed to each command can be omitted, if it is then the MPD_HOST environment variable will be used. Like the MPD_HOST variable, the hostname can be of the form &quot;password@hostname&quot; to specify a password. If any hostname is &quot;-&quot;, the MPD_HOST setting will be used.</p>
<p>The full list of state that is handled is:</p>
<dl> 
<dt>the contents of the playlist</dt> 
 
<dt>the playback state (playing, paused, stopped)</dt> 
 
<dt>the currently playing song</dt> 
 
<dt>the position within the playing song</dt> 
 
<dt>the volume control</dt> 
 
<dt>the repeat, random, and cross fade settings</dt> 

</dl> <h2>LIMITATIONS</h2>
<p>The host that state is transferred to must have the playing song available in its library, with the same filename. It's ok if some other songs in the playlist are not available; such songs will be skipped.</p>
<p><b>mpcp</b> cannot perfectly synchronise playback between the two daemons. Network latency and timing prevent this. It should manage better than 0.5 second accuracy. If you need better accuracy of synchronised playback, you should probably use Pulse Audio.</p> <h2>BUGS</h2>
<p>The file format is not the same that mpd uses for saving its own state, which would be nice.</p> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
