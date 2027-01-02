---
title: "mpinsert(1)"
name: "mpinsert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpinsert/"
description: "mpinsert – insert song after currently playing song"
---

<p>mpinsert – insert song after currently playing song</p> <h2>SYNOPSIS</h2>
<pre><code>mpinsert [-n] [song ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpinsert</b> inserts a song (or songs) into the playlist directly after the currently playing song.</p>
<p>If no songs are specified on the command line, it will read a list from stdin.</p>
<p>Songs may be specified the same as they would be to mpc add: As paths to files in the music database, or urls to stream.</p>
<p>You can also enter the name of a playlist, or part of the name of an album, artist, or song. Matching items will be added to the playlist.</p>
<p>(If the perl String::Approx module is available, it will be used to handle typos, etc in the names you enter.)</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Print the playlist position number that the first song was inserted at.</dd> 
<dt>-p</dt> 
<dd>Play the song after inserting it.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2007-2009 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
