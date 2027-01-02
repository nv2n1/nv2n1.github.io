---
title: "Config::MVP::Reader::Findable(3)"
name: "config-mvp-reader-findable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-reader-findable/"
description: "Config::MVP::Reader::Findable – a config class that Config::MVP::Reader::Finder can find"
---

<p>Config::MVP::Reader::Findable – a config class that Config::MVP::Reader::Finder can find</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>Config::MVP::Reader::Findable is a role meant to be composed alongside Config::MVP::Reader.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>refined_location</h3>
<p>This method is used to decide whether a Findable reader can read a specific thing under the $location argument passed to &quot;read_config&quot;. The location could be a directory or base file name or dbh or almost anything else. This method will return false if it can't find anything to read. If it can find something to read, it will return a new (or unchanged) value for $location to be used in reading the config.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
