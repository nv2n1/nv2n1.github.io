---
title: "Audio::MPD::Common::Status(3)"
name: "audio-mpd-common-status"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-status/"
description: "Audio::MPD::Common::Status – class representing MPD status"
---

<p>Audio::MPD::Common::Status – class representing MPD status</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>The MPD server maintains some information on its current state. Those information can be queried with mpd modules. Some of those information are served to you as an Audio::MPD::Common::Status object.</p>
<p>An Audio::MPD::Common::Status object does <b>not</b> update itself regularly, and thus should be used immediately.</p>
<p>Note: one should <b>never</b> ever instantiate an Audio::MPD::Common::Status object directly - use the mpd modules instead.</p> <h2>ATTRIBUTES</h2> <h3>$status-&gt;audio;</h3>
<p>A string with the sample rate of the song currently playing, number of bits of the output and number of channels (2 for stereo) - separated by a colon.</p> <h3>$status-&gt;bitrate;</h3>
<p>The instantaneous bitrate in kbps.</p> <h3>$status-&gt;error;</h3>
<p>May appear in special error cases, such as when disabling output.</p> <h3>$status-&gt;playlist;</h3>
<p>The playlist version number, that changes every time the playlist is updated.</p> <h3>$status-&gt;playlistlength;</h3>
<p>The number of songs in the playlist.</p> <h3>$status-&gt;random;</h3>
<p>Whether the playlist is read randomly or not.</p> <h3>$status-&gt;repeat;</h3>
<p>Whether the song is repeated or not.</p> <h3>$status-&gt;song;</h3>
<p>The offset of the song currently played in the playlist.</p> <h3>$status-&gt;songid;</h3>
<p>The song id (MPD id) of the song currently played.</p> <h3>$status-&gt;state;</h3>
<p>The state of MPD server. Either &quot;play&quot;, &quot;stop&quot; or &quot;pause&quot;.</p> <h3>$status-&gt;time;</h3>
<p>An Audio::MPD::Common::Time object, representing the time elapsed / remainging and total. See the associated pod for more details.</p> <h3>$status-&gt;updating_db;</h3>
<p>An integer, representing the current update job.</p> <h3>$status-&gt;volume;</h3>
<p>The current MPD volume - an integer between 0 and 100.</p> <h3>$status-&gt;xfade;</h3>
<p>The crossfade in seconds.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
