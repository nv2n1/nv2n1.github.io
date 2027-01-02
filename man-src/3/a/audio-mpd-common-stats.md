---
title: "Audio::MPD::Common::Stats(3)"
name: "audio-mpd-common-stats"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-stats/"
description: "Audio::MPD::Common::Stats – class representing MPD stats"
---

<p>Audio::MPD::Common::Stats – class representing MPD stats</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>The MPD server maintains some general information. Those information can be queried with the mpd modules. Some of those information are served to you as an Audio::MPD::Common::Stats object.</p>
<p>An Audio::MPD::Common::Stats object does <b>not</b> update itself regularly, and thus should be used immediately.</p>
<p>Note: one should <b>never</b> ever instantiate an Audio::MPD::Common::Stats object directly - use the mpd modules instead.</p> <h2>ATTRIBUTES</h2> <h3>$stats-&gt;artists;</h3>
<p>Number of artists in the music database.</p> <h3>$stats-&gt;albums;</h3>
<p>Number of albums in the music database.</p> <h3>$stats-&gt;songs;</h3>
<p>Number of songs in the music database.</p> <h3>$stats-&gt;uptime;</h3>
<p>Daemon uptime (time since last startup) in seconds.</p> <h3>$stats-&gt;playtime;</h3>
<p>Time length of music played.</p> <h3>$stats-&gt;db_playtime;</h3>
<p>Sum of all song times in the music database.</p> <h3>$stats-&gt;db_update;</h3>
<p>Last database update in UNIX time.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
