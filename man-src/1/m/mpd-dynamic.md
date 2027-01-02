---
title: "mpd-dynamic(1)"
name: "mpd-dynamic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpd-dynamic/"
description: "mpd-dynamic – a dynamic playlist for mpd"
---

<p>mpd-dynamic – a dynamic playlist for mpd</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>DESCRIPTION</h2>
<p>This program implements a dynamic playlist for MPD, build on top of the Audio::MPD perl module.</p>
<p>MPD (music player daemon) is a cool music player, but it lacks a dynamic playlist. A dynamic playlist is a playlist that will change automatically over time. In particular, it will remove already played songs (keeping at most a given number of songs) and add new songs to the playlist so it never fall short of songs.</p>
<p>Note that since mpd is a daemon needing no gui to work, &quot;mpd-dynamic&quot; is also a daemon. That is, it will fork and do all its work from the background. This way, you can fire &quot;mpd&quot; and &quot;mpd-dynamic&quot; and forget completely about your music (especially since &quot;mpd-dynamic&quot; is a low-resource program): it will just be there! :-)</p> <h2>USAGE</h2>
<pre>    mpd-dynamic [options]
</pre> <h2>OPTIONS</h2> <h3>General behaviour</h3>
<p>You can customize the usage of mpd-dynamic with the following options:</p>
<dl> 
<dt>-o[ld] &lt;old&gt;</dt> 
<dd>Number of old tracks to keep in the backlog. Defaults to 10.</dd> 
<dt>-n[ew] &lt;new&gt;</dt> 
<dd>Number of new tracks to keep in the to-be-played playlist. Defaults to 10.</dd> 
<dt>-s[leep] &lt;sleep&gt;</dt> 
<dd>Time spent sleeping (in seconds) before checking if playlist should be updated. Default to 5 seconds.</dd> 
<dt>-d[ebug]</dt> 
<dd>Run mpd-dynamic in debug mode. In particular, the program will not daemonize itself. Default to false.</dd> 
<dt>-e[ncoding] &lt;encoding&gt;</dt> 
<dd>Print debug messages with this encoding. Since mpd-dynamic is meant to be a silent daemon, this option will not be used outside of debug mode. Default to &quot;utf-8&quot;.</dd> 
<dt>--version</dt> 
 
<dt>--usage</dt> 
 
<dt>--help</dt> 
 
<dt>--man</dt> 
<dd>Print the usual program information</dd>
</dl>
<p>Note however that those flags are optional: since &quot;mpd-dynamic&quot; comes with some sane defaults, you can fire &quot;mpd-dynamic&quot; as is.</p> <h3>Ratings</h3>
<p>You can also take advantage of ratings if you want. With those options, songs need to have at least a given rating (or no rating yet) to be inserted: this way, you will only listen to your favorite songs!</p>
<p>Ratings can be created / updated with &quot;mpd-rate&quot;.</p>
<p>Note that if you supply a non-existant rating db-file, the rating mechanism will be ignored. The following options control the rating mechanism:</p>
<dl> 
<dt>-r[atings] &lt;ratings&gt;</dt> 
<dd>The path of a db file with the ratings per song. The keys are the song path (relative to MPD root), and the value is an integer (the rating). Default to &quot;~/.mpd/ratings.db&quot;.</dd> 
<dt>-m[in[imum]] &lt;min&gt;</dt> 
<dd>The minimum rating for a song to be inserted in the playlist. Default to 4.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
