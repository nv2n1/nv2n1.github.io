---
title: "Dist::Zilla::Plugin::GatherDir::Template(3)"
name: "dist-zilla-plugin-gatherdir-template"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-gatherdir-template/"
description: "Dist::Zilla::Plugin::GatherDir::Template – gather all the files in a directory and use them as templates"
---

<p>Dist::Zilla::Plugin::GatherDir::Template – gather all the files in a directory and use them as templates</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of the GatherDir plugin. It works just like its parent class, except that each gathered file is processed through Text::Template.</p>
<p>The variables $plugin and $dist will be provided to the template, set to the GatherDir::Template plugin and the Dist::Zilla object, respectively.</p>
<p>It is meant to be used when minting dists with &quot;dzil new&quot;, but could be used in building existing dists, too.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>rename</h3>
<p>Use this to rename files while they are being gathered. This is a list of key/value pairs, specified thus:</p>

<pre>    [GatherDir::Template]
    rename.DISTNAME = $dist-&gt;name =~ s/...//r
    rename.DISTVER  = $dist-&gt;version
</pre>
<p>This example will replace the tokens &quot;DISTNAME&quot; and &quot;DISTVER&quot; with the expressions they are associated with. These expressions will be treated as though they were miniature Text::Template sections, and hence will receive the same variables that the file itself receives, i.e. $dist and $plugin.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
