---
title: "Audio::MPD::Common::Output(3)"
name: "audio-mpd-common-output"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-output/"
description: "Audio::MPD::Common::Output – class representing MPD output"
---

<p>Audio::MPD::Common::Output – class representing MPD output</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>The MPD server can have various outputs defined, generally one per sound card. Those output can be queried with the mpd modules. Some of those information are served to you as an Audio::MPD::Common::Output object.</p>
<p>An Audio::MPD::Common::Output object does <b>not</b> update itself regularly, and thus should be used immediately.</p>
<p>Note: one should <b>never</b> ever instantiate an Audio::MPD::Common::Output object directly - use the mpd modules instead.</p> <h2>ATTRIBUTES</h2> <h3>$output-&gt;id;</h3>
<p>Internal MPD id for the output.</p> <h3>$output-&gt;name;</h3>
<p>Friendly-name for the output.</p> <h3>$output-&gt;enabled;</h3>
<p>Boolean stating whether the output is enabled or not.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
