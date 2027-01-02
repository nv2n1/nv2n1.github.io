---
title: "sats(1)"
name: "sats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sats/"
description: "sats – mpd stop after this song"
---

<p>sats – mpd stop after this song</p> <h2>SYNOPSIS</h2>
<pre><code>sats [-d] [-n num] [host]</code></pre><h2>DESCRIPTION</h2>
<p><b>sats</b> is an acronym for Stop After This Song. It will wait for playback of the currently playing song to finish, and then tell mpd to stop playing.</p>
<p>If the hostname is omitted, the MPD_HOST environment variable will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Daemonize rather than waiting in the foreground for the song to stop playing.</dd> 
<dt>-n num</dt> 
<dd>Stop after <b>num</b> songs (default is 1).</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2007 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
