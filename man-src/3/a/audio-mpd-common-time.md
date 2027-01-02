---
title: "Audio::MPD::Common::Time(3)"
name: "audio-mpd-common-time"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-time/"
description: "Audio::MPD::Common::Time – class representing time of current song"
---

<p>Audio::MPD::Common::Time – class representing time of current song</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>Audio::MPD::Common::Status returns some time information with the time() accessor. This information relates to the elapsed time of the current song, as well as the remaining and total time. This information is encapsulated in an Audio::MPD::Common::Time object.</p>
<p>An Audio::MPD::Common::Time object does <b>not</b> update itself regularly, and thus should be used immediately.</p>
<p>Note: one should <b>never</b> ever instantiate an Audio::MPD::Common::Time object directly - use the mpd modules instead.</p> <h2>ATTRIBUTES</h2> <h3>$time-&gt;time;</h3>
<p>The time passed to the constructor, used to compute all others values (see methods). It is the time value (on the &quot;time&quot; line) of what the MPD server returns to the status command. Defaults to &quot;0:0&quot;.</p> <h2>METHODS</h2> <h3>my $str = $time-&gt;sofar;</h3>
<p>Return elapsed $time (&quot;minutes:seconds&quot; format).</p> <h3>my $str = $time-&gt;left;</h3>
<p>Return remaining $time (&quot;minutes:seconds&quot; format).</p> <h3>my $str = $time-&gt;left;</h3>
<p>Return total $time (&quot;minutes:seconds&quot; format).</p> <h3>my $percent = $time-&gt;percent;</h3>
<p>Return elapsed $time (percentage, 1 digit).</p> <h3>my $secs = $time-&gt;seconds_sofar;</h3>
<p>Return elapsed $time in seconds.</p> <h3>my $secs = $time-&gt;seconds_left;</h3>
<p>Return remaining $time in seconds.</p> <h3>my $secs = $time-&gt;seconds_total;</h3>
<p>Return total $time in seconds.</p> <h3>my $mins = $time-&gt;sofar_mins;</h3>
<p>Return minutes part of elapsed $time.</p> <h3>my $secs = $time-&gt;sofar_secs;</h3>
<p>Return seconds part of elapsed $time.</p> <h3>my $mins = $time-&gt;left_mins;</h3>
<p>Return minutes part of remaining $time.</p> <h3>my $secs = $time-&gt;left_secs;</h3>
<p>Return seconds part of remaining $time.</p> <h3>my $mins = $time-&gt;total_mins;</h3>
<p>Return minutes part of total $time.</p> <h3>my $mins = $time-&gt;total_secs;</h3>
<p>Return seconds part of total $time.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
