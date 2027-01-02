---
title: "Dist::Zilla::Plugin::PodVersion(3)"
name: "dist-zilla-plugin-podversion"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-podversion/"
description: "Dist::Zilla::Plugin::PodVersion – add a VERSION head1 to each Perl document"
---

<p>Dist::Zilla::Plugin::PodVersion – add a VERSION head1 to each Perl document</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin adds a &quot;=head1 VERSION&quot; section to most perl files in the distribution, indicating the version of the dist being built. This section is added after &quot;=head1 NAME&quot;. If there is no such section, the version section will not be added.</p>
<p>Note that this plugin is not useful if you are using the [PodWeaver] plugin, as it also adds a &quot;=head1 VERSION&quot; section (via the [Version] section).</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: PkgVersion, AutoVersion, NextRelease.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
