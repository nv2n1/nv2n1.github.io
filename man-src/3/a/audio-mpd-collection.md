---
title: "Audio::MPD::Collection(3)"
name: "audio-mpd-collection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-collection/"
description: "Audio::MPD::Collection – class to query MPD's collection"
---

<p>Audio::MPD::Collection – class to query MPD's collection</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>SYNOPSIS</h2>
<pre><code>    my @songs = $mpd-&gt;collection-&gt;all_songs;
    # and lots of other methods</code></pre><h2>DESCRIPTION</h2>
<p>Audio::MPD::Collection is a class meant to access &amp; query MPD's collection. You will be able to use those high-level methods instead of using the low-level methods provided by mpd itself.</p>
<p>Note that you're not supposed to call the constructor yourself, an Audio::MPD::Collection is automatically created for you during the creation of an Audio::MPD object - it can then be used with the &quot;collection()&quot; accessor.</p> <h2>RETRIEVING SONGS &amp; DIRECTORIES</h2> <h3>all_items</h3>
<pre>    my @items = $coll-&gt;all_items( [$path] );
</pre>
<p>Return <b>all</b> Audio::MPD::Common::Items (both songs &amp; directories) currently known by mpd.</p>
<p>If $path is supplied (relative to mpd root), restrict the retrieval to songs and dirs in this directory.</p> <h3>all_items_simple</h3>
<pre>    my @items = $coll-&gt;all_items_simple( [$path] );
</pre>
<p>Return <b>all</b> Audio::MPD::Common::Items (both songs &amp; directories) currently known by mpd.</p>
<p>If $path is supplied (relative to mpd root), restrict the retrieval to songs and dirs in this directory.</p>
<p><b>/!\ Warning</b>: the Audio::MPD::Common::Item::Song objects will only have their tag &quot;file&quot; filled. Any other tag will be empty, so don't use this sub for any other thing than a quick scan!</p> <h3>items_in_dir</h3>
<pre>    my @items = $coll-&gt;items_in_dir( [$path] );
</pre>
<p>Return the items in the given $path. If no $path supplied, do it on mpd's root directory.</p>
<p>Note that this sub does not work recusrively on all directories.</p> <h2>RETRIEVING THE WHOLE COLLECTION</h2> <h3>all_songs</h3>
<pre>    my @songs = $coll-&gt;all_songs( [$path] );
</pre>
<p>Return <b>all</b> Audio::MPD::Common::Item::Songs currently known by mpd.</p>
<p>If $path is supplied (relative to mpd root), restrict the retrieval to songs and dirs in this directory.</p> <h3>all_albums</h3>
<pre>    my @albums = $coll-&gt;all_albums;
</pre>
<p>Return the list of all albums (strings) currently known by mpd.</p> <h3>all_artists</h3>
<pre>    my @artists = $coll-&gt;all_artists;
</pre>
<p>Return the list of all artists (strings) currently known by mpd.</p> <h3>all_titles</h3>
<pre>    my @titles = $coll-&gt;all_titles;
</pre>
<p>Return the list of all song titles (strings) currently known by mpd.</p> <h3>all_pathes</h3>
<pre>    my @pathes = $coll-&gt;all_pathes;
</pre>
<p>Return the list of all pathes (strings) currently known by mpd.</p> <h3>all_playlists</h3>
<pre>    my @lists = $coll-&gt;all_playlists;
</pre>
<p>Return the list of all playlists (strings) currently known by mpd.</p> <h3>all_genres</h3>
<pre>    my @genres = $coll-&gt;all_genres;
</pre>
<p>Return the list of all genres (strings) currently known by mpd.</p> <h2>PICKING A SONG</h2> <h3>song</h3>
<pre>    my $song = $coll-&gt;song( $path );
</pre>
<p>Return the Audio::MPD::Common::Item::Song which correspond to $path.</p> <h3>songs_with_filename_partial</h3>
<pre>    my @songs = $coll-&gt;songs_with_filename_partial( $string );
</pre>
<p>Return the Audio::MPD::Common::Item::Songs containing $string in their path.</p> <h2>SONGS, ALBUMS, ARTISTS &amp; GENRES RELATIONS</h2> <h3>albums_by_artist</h3>
<pre>    my @albums = $coll-&gt;albums_by_artist( $artist );
</pre>
<p>Return all albums (strings) performed by $artist or where $artist participated.</p> <h3>songs_by_artist</h3>
<pre>    my @songs = $coll-&gt;songs_by_artist( $artist );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs performed by $artist.</p> <h3>songs_by_artist_partial</h3>
<pre>    my @songs = $coll-&gt;songs_by_artist_partial( $string );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs performed by an artist with $string in her name.</p> <h3>songs_from_album</h3>
<pre>    my @songs = $coll-&gt;songs_from_album( $album );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs appearing in $album.</p> <h3>songs_from_album_partial</h3>
<pre>    my @songs = $coll-&gt;songs_from_album_partial( $string );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs appearing in album containing $string.</p> <h3>songs_with_title</h3>
<pre>    my @songs = $coll-&gt;songs_with_title( $title );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs which title is exactly $title.</p> <h3>songs_with_title_partial</h3>
<pre>    my @songs = $coll-&gt;songs_with_title_partial( $string );
</pre>
<p>Return all Audio::MPD::Common::Item::Songs where $string is part of the title.</p> <h3>artists_by_genre</h3>
<pre>    my @artists = $coll-&gt;artists_by_genre( $genre );
</pre>
<p>Return all artists (strings) of $genre.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
