---
title: "Audio::MPD::Common::Item(3)"
name: "audio-mpd-common-item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-item/"
description: "Audio::MPD::Common::Item – a generic collection item"
---

<p>Audio::MPD::Common::Item – a generic collection item</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>SYNOPSIS</h2>
<pre><code>    my $item = Audio::MPD::Common::Item-&gt;new( %params );</code></pre><h2>DESCRIPTION</h2>
<p>Audio::MPD::Common::Item is a virtual class representing a generic item of mpd's collection. It can be either a song, a directory or a playlist.</p>
<p>Depending on the params given to &quot;new&quot;, it will create and return an Audio::MPD::Common::Item::Song, an Audio::MPD::Common::Item::Directory or an Audio::MPD::Common::Playlist object. Currently, the discrimination is done on the existence of the &quot;file&quot; key of %params.</p> <h2>METHODS</h2> <h3>my $item = Audio::MPD::Common::Item-&gt;new( %params );</h3>
<p>Create and return either an Audio::MPD::Common::Item::Song, an Audio::MPD::Common::Item::Directory or an Audio::MPD::Common::Playlist object, depending on the existence of a key &quot;file&quot;, &quot;directory&quot; or &quot;playlist&quot; (respectively).</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
