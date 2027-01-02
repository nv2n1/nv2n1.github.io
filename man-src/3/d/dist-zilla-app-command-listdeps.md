---
title: "Dist::Zilla::App::Command::listdeps(3)"
name: "dist-zilla-app-command-listdeps"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-listdeps/"
description: "Dist::Zilla::App::Command::listdeps – print your distribution's prerequisites"
---

<p>Dist::Zilla::App::Command::listdeps – print your distribution's prerequisites</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  $ dzil listdeps | cpan</code></pre><h2>DESCRIPTION</h2>
<p>This is a command plugin for Dist::Zilla. It provides the &quot;listdeps&quot; command, which prints your distribution's prerequisites. You could pipe that list to a CPAN client like cpan to install all of the dependencies in one quick go.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>OPTIONS</h2> <h3>--author (or --develop)</h3>
<p>Include author dependencies (those listed under &quot;develop_requires&quot;).</p> <h3>--missing</h3>
<p>List only dependencies which are unsatisfied.</p> <h3>--requires / --no-requires</h3>
<p>Add required dependencies to the list (or don't).</p>
<p>Default: on.</p> <h3>--recommends / --no-recommends</h3>
<p>Add recommended dependencies to the list (or don't).</p>
<p>Default: on.</p> <h3>--suggests / --no-suggests</h3>
<p>Add suggested dependencies to the list (or don't).</p>
<p>Default: off.</p> <h3>--versions</h3>
<p>Also display the required versions of listed modules.</p> <h3>--cpanm-versions</h3>
<p>Also display the required versions of listed modules, but in a format suitable for piping into <i>cpanm</i>.</p> <h3>--json</h3>
<p>Lists all prerequisites in JSON format, as they would appear in META.json (broken out into phases and types)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code was originally more or less a direct copy of Marcel Gruenauer (hanekomu) Dist::Zilla::App::Command::prereqs, updated to work with the Dist::Zilla v2 API.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
