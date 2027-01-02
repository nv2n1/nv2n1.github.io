---
title: "Dist::Zilla::PluginBundle::Basic(3)"
name: "dist-zilla-pluginbundle-basic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-pluginbundle-basic/"
description: "Dist::Zilla::PluginBundle::Basic – the basic plugins to maintain and release CPAN dists"
---

<p>Dist::Zilla::PluginBundle::Basic – the basic plugins to maintain and release CPAN dists</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin is meant to be a basic &quot;first step&quot; bundle for using Dist::Zilla. It won't munge any of your code, but will generate a <i>Makefile.PL</i> and allows easy, reliable releasing of distributions.</p>
<p>It includes the following plugins with their default configuration:</p>
<ul> <li>Dist::Zilla::Plugin::GatherDir</li> <li>Dist::Zilla::Plugin::PruneCruft</li> <li>Dist::Zilla::Plugin::ManifestSkip</li> <li>Dist::Zilla::Plugin::MetaYAML</li> <li>Dist::Zilla::Plugin::License</li> <li>Dist::Zilla::Plugin::Readme</li> <li>Dist::Zilla::Plugin::ExtraTests</li> <li>Dist::Zilla::Plugin::ExecDir</li> <li>Dist::Zilla::Plugin::ShareDir</li> <li>Dist::Zilla::Plugin::MakeMaker</li> <li>Dist::Zilla::Plugin::Manifest</li> <li>Dist::Zilla::Plugin::TestRelease</li> <li>Dist::Zilla::Plugin::ConfirmRelease</li> <li>Dist::Zilla::Plugin::UploadToCPAN</li>
</ul> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: @Filter.</p>
<p>Dist::Zilla roles: PluginBundle, PluginBundle::Easy.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
