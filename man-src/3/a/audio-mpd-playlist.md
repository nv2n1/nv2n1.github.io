---
title: "Audio::MPD::Playlist(3)"
name: "audio-mpd-playlist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-playlist/"
description: "Audio::MPD::Playlist – class to mess MPD's playlist"
---

<p>Audio::MPD::Playlist – class to mess MPD's playlist</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>SYNOPSIS</h2>
<pre><code>    $mpd-&gt;playlist-&gt;shuffle;
    # and lots of other methods</code></pre><h2>DESCRIPTION</h2>
<p>Audio::MPD::Playlist is a class meant to access &amp; update MPD's playlist.</p>
<p>Note that you're not supposed to call the constructor yourself, an Audio::MPD::Playlist is automatically created for you during the creation of an Audio::MPD object - it can then be used with the &quot;playlist()&quot; accessor.</p> <h2>RETRIEVING INFORMATION</h2> <h3>as_items</h3>
<pre>    my @items = $pl-&gt;as_items;
</pre>
<p>Return an array of Audio::MPD::Common::Item::Songs, one for each of the songs in the current playlist.</p> <h3>items_changed_since</h3>
<pre>    my @items = $pl-&gt;items_changed_since( $plversion );
</pre>
<p>Return a list with all the songs (as Audio::MPD::Common::Item::Song objects) added to the playlist since playlist $plversion.</p> <h2>ADDING / REMOVING SONGS</h2> <h3>add</h3>
<pre>    $pl-&gt;add( $path [, $path [...] ] );
</pre>
<p>Add the songs identified by $path (relative to MPD's music directory) to the current playlist. No return value.</p> <h3>delete</h3>
<pre>    $pl-&gt;delete( $song [, $song [...] ] );
</pre>
<p>Remove the specified $song numbers (starting from 0) from the current playlist. No return value.</p> <h3>deleteid</h3>
<pre>    $pl-&gt;deleteid( $songid [, $songid [...] ] );
</pre>
<p>Remove the specified $songids (as assigned by mpd when inserted in playlist) from the current playlist. No return value.</p> <h3>clear</h3>
<pre>    $pl-&gt;clear;
</pre>
<p>Remove all the songs from the current playlist. No return value.</p> <h3>crop</h3>
<pre>    $pl-&gt;crop;
</pre>
<p>Remove all of the songs from the current playlist <b>except</b> the song currently playing.</p> <h2>CHANGING PLAYLIST ORDER</h2> <h3>shuffle</h3>
<pre>    $pl-&gt;shuffle;
</pre>
<p>Shuffle the current playlist. No return value.</p> <h3>swap</h3>
<pre>    $pl-&gt;swap( $song1, $song2 );
</pre>
<p>Swap positions of song number $song1 and $song2 in the current playlist. No return value.</p> <h3>swapid</h3>
<pre>    $pl-&gt;swapid( $songid1, $songid2 );
</pre>
<p>Swap the positions of song ID $songid1 with song ID $songid2 in the current playlist. No return value.</p> <h3>move</h3>
<pre>    $pl-&gt;move( $song, $newpos );
</pre>
<p>Move song number $song to the position $newpos. No return value.</p> <h3>moveid</h3>
<pre>    $pl-&gt;moveid( $songid, $newpos );
</pre>
<p>Move song ID $songid to the position $newpos. No return value.</p> <h2>MANAGING PLAYLISTS</h2> <h3>load</h3>
<pre>    $pl-&gt;load( $playlist );
</pre>
<p>Load list of songs from specified $playlist file. No return value.</p> <h3>save</h3>
<pre>    $pl-&gt;save( $playlist );
</pre>
<p>Save the current playlist to a file called $playlist in MPD's playlist directory. No return value.</p> <h3>rm</h3>
<pre>    $pl-&gt;rm( $playlist );
</pre>
<p>Delete playlist named $playlist from MPD's playlist directory. No return value.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
