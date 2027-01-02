---
title: "Dist::Zilla::PluginBundle::Classic(3)"
name: "dist-zilla-pluginbundle-classic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-pluginbundle-classic/"
description: "Dist::Zilla::PluginBundle::Classic – the classic (old) default configuration for Dist::Zilla"
---

<p>Dist::Zilla::PluginBundle::Classic – the classic (old) default configuration for Dist::Zilla</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This bundle is more or less the original configuration bundled with Dist::Zilla. More than likely, you'd rather be using @Basic or a more complex bundle. This one will muck around with your code by adding $VERSION declarations and will mess with you Pod by adding a &quot;=head1 VERSION&quot; section, but it won't get you a lot of more useful features like autoversioning, autoprereqs, or Pod::Weaver.</p>
<p>It includes the following plugins with their default configuration:</p>
<ul> <li>Dist::Zilla::Plugin::GatherDir</li> <li>Dist::Zilla::Plugin::PruneCruft</li> <li>Dist::Zilla::Plugin::ManifestSkip</li> <li>Dist::Zilla::Plugin::MetaYAML</li> <li>Dist::Zilla::Plugin::License</li> <li>Dist::Zilla::Plugin::Readme</li> <li>Dist::Zilla::Plugin::PkgVersion</li> <li>Dist::Zilla::Plugin::PodVersion</li> <li>Dist::Zilla::Plugin::PodCoverageTests</li> <li>Dist::Zilla::Plugin::PodSyntaxTests</li> <li>Dist::Zilla::Plugin::ExtraTests</li> <li>Dist::Zilla::Plugin::ExecDir</li> <li>Dist::Zilla::Plugin::ShareDir</li> <li>Dist::Zilla::Plugin::MakeMaker</li> <li>Dist::Zilla::Plugin::Manifest</li> <li>Dist::Zilla::Plugin::ConfirmRelease</li> <li>Dist::Zilla::Plugin::UploadToCPAN</li>
</ul> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>@Basic</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
