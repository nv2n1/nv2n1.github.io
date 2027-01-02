---
title: "Config::MVP::Reader::Findable::ByExtension(3)"
name: "config-mvp-reader-findable-byextension"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-reader-findable-byextension/"
description: "Config::MVP::Reader::Findable::ByExtension – a Findable Reader that looks for files by extension"
---

<p>Config::MVP::Reader::Findable::ByExtension – a Findable Reader that looks for files by extension</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>default_extension</h3>
<p>This method, <b>which must be composed by classes including this role</b>, returns the default extension used by files in the format this reader can read.</p>
<p>When the Finder tries to find configuration, it have a directory root and a basename. Each (Findable) reader that it tries in turn will look for a file <i>basename.extension</i> in the root directory. If exactly one file is found, that file is read.</p> <h3>refined_location</h3>
<p>This role provides a default implementation of the &quot;refined_location&quot; method required by Config::MVP::Reader. It will return a filename based on the original location, if a file exists matching that location plus the reader's &quot;default_extension&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
