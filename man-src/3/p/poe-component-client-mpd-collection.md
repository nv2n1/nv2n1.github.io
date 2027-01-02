---
title: "POE::Component::Client::MPD::Collection(3)"
name: "poe-component-client-mpd-collection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-collection/"
description: "POE::Component::Client::MPD::Collection – module handling collection commands"
---

<p>POE::Component::Client::MPD::Collection – module handling collection commands</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>DESCRIPTION</h2>
<p>POE::Component::Client::MPD::Collection is responsible for handling general purpose commands. They are in a dedicated module to achieve easier code maintenance.</p>
<p>To achieve those commands, send the corresponding event to the POE::Component::Client::MPD session you created: it will be responsible for dispatching the event where it is needed. Under no circumstance should you call directly subs or methods from this module directly.</p>
<p>Read POE::Component::Client::MPD's pod to learn how to deal with answers from those commands.</p>
<p>Following is a list of collection-related events accepted by POCOCM.</p> <h2>RETRIEVING SONGS &amp; DIRECTORIES</h2> <h3>coll.all_items( [$path] )</h3>
<p>Return all Audio::MPD::Common::Items (both songs &amp; directories) currently known by mpd.</p>
<p>If $path is supplied (relative to mpd root), restrict the retrieval to songs and dirs in this directory.</p> <h3>coll.all_items_simple( [$path] )</h3>
<p>Return all Audio::MPD::Common::Items (both songs &amp; directories) currently known by mpd.</p>
<p>If $path is supplied (relative to mpd root), restrict the retrieval to songs and dirs in this directory.</p>
<p><b>/!\ Warning</b>: the Audio::MPD::Common::Item::Song objects will only have their attribute file filled. Any other attribute will be empty, so don't use this sub for any other thing than a quick scan!</p> <h3>coll.items_in_dir( [$path] )</h3>
<p>Return the items in the given $path. If no $path supplied, do it on mpd's root directory.</p>
<p>Note that this sub does not work recusrively on all directories.</p> <h2>RETRIEVING THE WHOLE COLLECTION</h2> <h3>coll.all_albums( )</h3>
<p>Return the list of all albums (strings) currently known by mpd.</p> <h3>coll.all_artists( )</h3>
<p>Return the list of all artists (strings) currently known by mpd.</p> <h3>coll.all_titles( )</h3>
<p>Return the list of all titles (strings) currently known by mpd.</p> <h3>coll.all_files( )</h3>
<p>Return a mpd_result event with the list of all filenames (strings) currently known by mpd.</p> <h2>PICKING A SONG</h2> <h3>coll.song( $path )</h3>
<p>Return the Audio::MPD::Common::Item::Song which correspond to $path.</p> <h3>coll.songs_with_filename_partial( $string )</h3>
<p>Return the Audio::MPD::Common::Item::Songs containing $string in their path.</p> <h2>SONGS, ALBUMS &amp; ARTISTS RELATIONS</h2> <h3>coll.albums_by_artist( $artist )</h3>
<p>Return all albums (strings) performed by $artist or where $artist participated.</p> <h3>coll.songs_by_artist( $artist )</h3>
<p>Return all Audio::MPD::Common::Item::Songs performed by $artist.</p> <h3>coll.songs_by_artist_partial( $artist )</h3>
<p>Return all Audio::MPD::Common::Item::Songs performed by $artist.</p> <h3>coll.songs_from_album( $album )</h3>
<p>Return all Audio::MPD::Common::Item::Songs appearing in $album.</p> <h3>coll.songs_from_album_partial( $string )</h3>
<p>Return all Audio::MPD::Common::Item::Songs appearing in album containing $string.</p> <h3>coll.songs_with_title( $title )</h3>
<p>Return all Audio::MPD::Common::Item::Songs which title is exactly $title.</p> <h3>coll.songs_with_title_partial( $string )</h3>
<p>Return all Audio::MPD::Common::Item::Songs where $string is part of the title.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
