---
title: "Dist::Zilla::App::Command::install(3)"
name: "dist-zilla-app-command-install"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-install/"
description: "Dist::Zilla::App::Command::install – install your dist"
---

<p>Dist::Zilla::App::Command::install – install your dist</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>Installs your distribution using a specified command.</p><pre><code>    dzil install [--install-command="cmd"]</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXAMPLE</h2>
<pre>    $ dzil install
    $ dzil install --install-command=&quot;cpan .&quot;
</pre> <h2>OPTIONS</h2> <h3>--install-command</h3>
<p>This defines what command to run after building the dist in the dist dir.</p>
<p>Any value that works with &quot;system&quot; is accepted.</p>
<p>If not specified, calls (roughly):</p>

<pre>    cpanm .
</pre>
<p>For more information, look at the install method in Dist::Zilla.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
