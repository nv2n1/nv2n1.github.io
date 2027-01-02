---
title: "Module::Build::Tiny(3)"
name: "module-build-tiny"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-tiny/"
description: "Module::Build::Tiny – A tiny replacement for Module::Build"
---

<p>Module::Build::Tiny – A tiny replacement for Module::Build</p> <h2>VERSION</h2>
<p>version 0.053</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Build::Tiny;
 Build_PL();</code></pre><h2>DESCRIPTION</h2>
<p>Many Perl distributions use a Build.PL file instead of a Makefile.PL file to drive distribution configuration, build, test and installation. Traditionally, Build.PL uses Module::Build as the underlying build system. This module provides a simple, lightweight, drop-in replacement.</p>
<p>Whereas Module::Build has over 6,700 lines of code; this module has less than 200, yet supports the features needed by most distributions.</p> <h3>Supported</h3>
<ul> <li>Pure Perl distributions</li> <li>Building XS or C</li> <li>Recursive test files</li> <li>MYMETA</li> <li>Man page generation</li> <li>Generated code from PL files</li> <li>Module sharedirs</li> <li>Dynamic prerequisites</li>
</ul> <h3>Not Supported</h3>
<ul> <li>HTML documentation generation</li> <li>Extending Module::Build::Tiny</li>
</ul> <h3>Directory structure</h3>
<p>Your .pm, .xs and .pod files must be in <i>lib/</i>. Any executables must be in <i>script/</i>. Test files must be in <i>t/</i>. Dist sharedirs must be in <i>share/</i>, module sharedirs are under <i>module-share</i> (e.g. <i>module-share/Foo-Bar</i> for module &quot;Foo::Bar&quot;).</p>
<p>&quot;.c&quot; files in the <i>src/</i> are compiled together with the .xs file matching the distribution name.</p> <h2>USAGE</h2>
<p>These all work pretty much like their Module::Build equivalents.</p> <h3>perl Build.PL</h3> <h3>Build [ build ]</h3> <h3>Build test</h3> <h3>Build install</h3>
<p>This supports the following options:</p>
<ul> <li>verbose</li> <li>install_base</li> <li>installdirs</li> <li>prefix</li> <li>install_path</li> <li>destdir</li> <li>uninst</li> <li>config</li> <li>pure-perl</li> <li>create_packlist</li>
</ul> <h2>AUTHORING</h2>
<p>This module doesn't support authoring. To develop modules using Module::Build::Tiny, usage of Dist::Zilla::Plugin::ModuleBuildTiny or App::ModuleBuildTiny is recommended.</p> <h2>CONFIG FILE AND ENVIRONMENT</h2>
<p>Options can be provided in the &quot;PERL_MB_OPT&quot; environment variable the same way they can with Module::Build. This should be done during the configuration stage.</p> <h3>Incompatibilities</h3>
<ul> <li>Argument parsing <p>Module::Build has an extremely permissive way of argument handling, Module::Build::Tiny only supports a (sane) subset of that. In particular, &quot;./Build destdir=/foo&quot; does not work, you will need to pass it as &quot;./Build --destdir=/foo&quot;.</p> </li> <li>.modulebuildrc <p>Module::Build::Tiny does not support .modulebuildrc files. In particular, this means that versions of local::lib older than 1.006008 may break with &quot;ERROR: Can't create /usr/local/somepath&quot;. If the output of &quot;perl -Mlocal::lib&quot; contains &quot;MODULEBUILDRC&quot; but not &quot;PERL_MB_OPT &quot;, you will need to upgrade it to resolve this issue.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Module::Build</p> <h2>AUTHORS</h2>
<ul> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Leon Timmermans, David Golden.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
