---
title: "Dist::Zilla::Plugin::ModuleBuild(3)"
name: "dist-zilla-plugin-modulebuild"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-modulebuild/"
description: "Dist::Zilla::Plugin::ModuleBuild – build a Build.PL that uses Module::Build"
---

<p>Dist::Zilla::Plugin::ModuleBuild – build a Build.PL that uses Module::Build</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin will create a <i>Build.PL</i> for installing the dist using Module::Build.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>mb_version</h3>
<p><b>Optional:</b> Specify the minimum version of Module::Build to depend on.</p>
<p>Defaults to 0.3601 if a sharedir is being used, otherwise 0.28.</p> <h3>mb_class</h3>
<p><b>Optional:</b> Specify the class to use to create the build object. Defaults to &quot;Module::Build&quot; itself. If another class is specified, then the value of mb_lib will be used to generate a line like &quot;use lib 'inc'&quot; to be added to the generated Build.PL file.</p> <h3>mb_lib</h3>
<p><b>Optional:</b> Specify the list of directories to be passed to lib when using mb_class. Defaults to &quot;inc&quot;.</p> <h3>build_element</h3>
<p>Anything given in a &quot;build_element&quot; option will be added as a build element with Module::Build's add_build_element method.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: @Basic, @Filter, MakeMaker, Manifest.</p>
<p>Dist::Zilla roles: BuildPL.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
