---
title: "Dist::Zilla::Plugin::MetaConfig(3)"
name: "dist-zilla-plugin-metaconfig"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-metaconfig/"
description: "Dist::Zilla::Plugin::MetaConfig – summarize Dist::Zilla configuration into distmeta"
---

<p>Dist::Zilla::Plugin::MetaConfig – summarize Dist::Zilla configuration into distmeta</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin adds a top-level &quot;x_Dist_Zilla&quot; key to the distmeta for the distribution. It describe the Dist::Zilla version used as well as all the plugins used. Each plugin's name, package, and version will be included. Plugins may augment their implementation of the Dist::Zilla::Role::ConfigDumper role methods to add more data to this dump.</p>
<p>More information may be added to the top-level of this metadata as time goes on.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla roles: MetaProvider.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
