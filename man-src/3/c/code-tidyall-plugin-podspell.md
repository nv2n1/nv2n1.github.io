---
title: "Code::TidyAll::Plugin::PodSpell(3)"
name: "code-tidyall-plugin-podspell"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-podspell/"
description: "Code::TidyAll::Plugin::PodSpell – Use Pod::Spell + ispell with tidyall"
---

<p>Code::TidyAll::Plugin::PodSpell – Use Pod::Spell + ispell with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   [PodSpell]
   select = lib/**/*.{pm,pod}
   ispell_argv = -p $ROOT/.ispell_english
   suggest = 1</code></pre><h2>DESCRIPTION</h2>
<p>Uses Pod::Spell in combination with ispell &lt;http://fmg-www.cs.ucla.edu/geoff/ispell.html&gt; to spell-check POD. Any seemingly misspelled words will be output one per line.</p>
<p>You can specify additional valid words by:</p>
<ul> <li>Adding them to your personal ispell dictionary, e.g. ~/.ispell_english</li> <li>Adding them to an ispell dictionary in the project root, then including this in the configuration:  <pre>    ispell_argv = -p $ROOT/.ispell_english
    </pre> </li>
</ul>
<p>The dictionary file should contain one word per line.</p> <h2>INSTALLATION</h2>
<p>Install ispell from your package manager or from the link above.</p> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>ispell_argv</h3>
<p>Arguments to pass to ispell. The &quot;-a&quot; flag will always be passed, in order to parse the results.</p> <h3>ispell_cmd</h3>
<p>The path for the &quot;ispell&quot; command. By default this is just &quot;ispell&quot;, meaning that the user's &quot;PATH&quot; will be searched for the command.</p> <h3>suggest</h3>
<p>If true, show suggestions next to misspelled words. Default is false.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
