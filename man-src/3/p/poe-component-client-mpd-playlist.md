---
title: "POE::Component::Client::MPD::Playlist(3)"
name: "poe-component-client-mpd-playlist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-playlist/"
description: "POE::Component::Client::MPD::Playlist – module handling playlist commands"
---

<p>POE::Component::Client::MPD::Playlist – module handling playlist commands</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>DESCRIPTION</h2>
<p>POE::Component::Client::MPD::Playlist is responsible for handling general purpose commands. They are in a dedicated module to achieve easier code maintenance.</p>
<p>To achieve those commands, send the corresponding event to the POCOCM session you created: it will be responsible for dispatching the event where it is needed. Under no circumstance should you call directly subs or methods from this module directly.</p>
<p>Read POCOCM's pod to learn how to deal with answers from those commands.</p>
<p>Following is a list of playlist-related events accepted by POCOCM.</p> <h2>RETRIEVING INFORMATION</h2> <h3>pl.as_items( )</h3>
<p>Return an array of Audio::MPD::Common::Item::Songs, one for each of the songs in the current playlist.</p> <h3>pl.items_changed_since( $plversion )</h3>
<p>Return a list with all the songs (as Audio::MPD::Common::Item::Song objects) added to the playlist since playlist $plversion.</p> <h2>ADDING / REMOVING SONGS</h2> <h3>pl.add( $path, $path, ... )</h3>
<p>Add the songs identified by $path (relative to MPD's music directory) to the current playlist.</p> <h3>pl.delete( $number, $number, ... )</h3>
<p>Remove song $number (starting from 0) from the current playlist.</p> <h3>pl.deleteid( $songid, $songid, ... )</h3>
<p>Remove the specified $songid (as assigned by mpd when inserted in playlist) from the current playlist.</p> <h3>pl.clear( )</h3>
<p>Remove all the songs from the current playlist.</p> <h3>pl.crop( )</h3>
<p>Remove all of the songs from the current playlist *except* the current one.</p> <h2>CHANGING PLAYLIST ORDER</h2> <h3>pl.shuffle( )</h3>
<p>Shuffle the current playlist.</p> <h3>pl.swap( $song1, $song2 )</h3>
<p>Swap positions of song number $song1 and $song2 in the current playlist.</p> <h3>pl.swapid( $songid1, $songid2 )</h3>
<p>Swap positions of song id $songid1 and $songid2 in the current playlist.</p> <h3>pl.move( $song, $newpos )</h3>
<p>Move song number $song to the position $newpos.</p> <h3>pl.moveid( $songid, $newpos )</h3>
<p>Move song id $songid to the position $newpos.</p> <h2>MANAGING PLAYLISTS</h2> <h3>pl.load( $playlist )</h3>
<p>Load list of songs from specified $playlist file.</p> <h3>pl.save( $playlist )</h3>
<p>Save the current playlist to a file called $playlist in MPD's playlist directory.</p> <h3>pl.rm( $playlist )</h3>
<p>Delete playlist named $playlist from MPD's playlist directory.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
