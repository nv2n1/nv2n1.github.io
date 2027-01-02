---
title: "Dist::Zilla::App::Command::authordeps(3)"
name: "dist-zilla-app-command-authordeps"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-authordeps/"
description: "Dist::Zilla::App::Command::authordeps – List your distribution's author dependencies"
---

<p>Dist::Zilla::App::Command::authordeps – List your distribution's author dependencies</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  $ dzil authordeps</code></pre><p>This will scan the dist.ini file and print a list of plugin modules that probably need to be installed for the dist to be buildable. This is a very naive scan, but tends to be pretty accurate. Modules can be added to its results by using special comments in the form:</p><pre><code>  ; authordep Some::Package</code></pre><p>In order to add authordeps to all distributions that use a certain plugin bundle (or plugin), just list them as prereqs of that bundle (e.g.: using Dist::Zilla::Plugin::Prereqs ).</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
