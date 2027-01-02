---
title: "Config::MVP::Reader::Finder(3)"
name: "config-mvp-reader-finder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-reader-finder/"
description: "Config::MVP::Reader::Finder – a reader that finds an appropriate file"
---

<p>Config::MVP::Reader::Finder – a reader that finds an appropriate file</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>The Finder reader multiplexes many other readers that implement the Config::MVP::Reader::Findable role. It uses Module::Pluggable to search for modules, limits them to objects implementing the Findable role, and then selects the those which report that they are able to read a configuration file found in the config root directory. If exactly one findable configuration reader finds a file, it is used to read the file and the configuration sequence is returned. Otherwise, an exception is raised.</p>
<p>Config::MVP::Reader::Finder's &quot;build_assembler&quot; method will decline a new assembler, so if none was passed to &quot;read_config&quot;, the Findable reader to which reading is delegated will be responsible for building the assembler, unless a Finder subclass overrides &quot;build_assembler&quot; to set a default across all possible delegates.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>default_search_path</h3>
<p>This is the default search path used to find configuration readers. This method should return a list, and by default returns:</p>

<pre>  qw( Config::MVP::Reader )
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
