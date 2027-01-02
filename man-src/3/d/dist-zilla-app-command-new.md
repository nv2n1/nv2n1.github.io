---
title: "Dist::Zilla::App::Command::new(3)"
name: "dist-zilla-app-command-new"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-new/"
description: "Dist::Zilla::App::Command::new – mint a new dist"
---

<p>Dist::Zilla::App::Command::new – mint a new dist</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>Creates a new Dist-Zilla based distribution under the current directory.</p><pre><code>  $ dzil new Main::Module::Name</code></pre><p>There are two arguments, "-p" and "-P". "-P" specify the minting profile provider and "-p" - the profile name.</p><p>The default profile provider first looks in the ~/.dzil/profiles/$profile_name and then among standard profiles, shipped with Dist::Zilla. For example:</p><pre><code>  $ dzil new -p work Corporate::Library</code></pre><p>This command would instruct "dzil" to look in ~/.dzil/profiles/work for a profile.ini (or other "profile" config file). If no profile name is given, "dzil" will look for the "default" profile. If no default directory exists, it will use a very simple configuration shipped with Dist::Zilla.</p><pre><code>  $ dzil new -P Foo Corporate::Library</code></pre><p>This command would instruct "dzil" to consult the Foo provider about the directory of 'default' profile.</p><p>Furthermore, it is possible to specify the default minting provider and profile in the ~/.dzil/config.ini file, for example:</p><pre><code>  [%Mint]
  provider = FooCorp
  profile = work</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
