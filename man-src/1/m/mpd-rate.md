---
title: "mpd-rate(1)"
name: "mpd-rate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpd-rate/"
description: "mpd-rate; – rate your songs for mpd-dynamic"
---

<p>mpd-rate; – rate your songs for mpd-dynamic</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>DESCRIPTION</h2>
<p>This program allows you to rate your songs, to allow mpd-dynamic to use ratings.</p> <h2>USAGE</h2>
<pre>    mpd-rate [options]
</pre> <h2>OPTIONS</h2>
<p>You can customize the usage of mpd-dynamic with the following options:</p>
<dl> 
<dt>-r[atings] &lt;ratings&gt;</dt> 
<dd>The path of a db file with the ratings per song. The keys are the song path (relative to MPD root), and the value is an integer (the rating). Default to &quot;~/.mpd/ratings.db&quot;.</dd> 
<dt>&lt;rating&gt;</dt> 
<dd>The rating you want to apply to the current song. If not supplied, will print its current rating.</dd> 
<dt>--version</dt> 
 
<dt>--usage</dt> 
 
<dt>--help</dt> 
 
<dt>--man</dt> 
<dd>Print the usual program information</dd>
</dl> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
