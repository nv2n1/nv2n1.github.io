---
title: "Dist::Zilla::Plugin::MetaYAML(3)"
name: "dist-zilla-plugin-metayaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-metayaml/"
description: "Dist::Zilla::Plugin::MetaYAML – produce a META.yml"
---

<p>Dist::Zilla::Plugin::MetaYAML – produce a META.yml</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin will add a <i>META.yml</i> file to the distribution.</p>
<p>For more information on this file, see Module::Build::API and CPAN::Meta.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>If given, parameter allows you to specify an alternate name for the generated file. It defaults, of course, to <i>META.yml</i>.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: @Basic, Manifest.</p>
<p>Dist::Zilla roles: FileGatherer.</p>
<p>Other modules: CPAN::Meta, CPAN::Meta::Spec, YAML.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
