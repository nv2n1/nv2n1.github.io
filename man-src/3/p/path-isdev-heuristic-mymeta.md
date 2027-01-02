---
title: "Path::IsDev::Heuristic::MYMETA(3)"
name: "path-isdev-heuristic-mymeta"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristic-mymeta/"
description: "Path::IsDev::Heuristic::MYMETA – Determine if a path contains MYMETA.(json|yml)"
---

<p>Path::IsDev::Heuristic::MYMETA – Determine if a path contains MYMETA.(json|yml)</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>DESCRIPTION</h2>
<p>This heuristic is intended as a guarantee that <b>SOME</b> kind of top level marker will be present in a distribution, as all the main tool-chains emit this file during &quot;configure&quot;.</p>
<p>Granted, this heuristic is expected to be <b>never</b> needed, as in order to create such a file, you first need a &quot;Build.PL&quot;/&quot;Makefile.PL&quot; to generate it.</p> <h2>METHODS</h2> <h3>&quot;files&quot;</h3>
<p>Files relevant to this heuristic</p>

<pre>    MYMETA.json
    MYMETA.yml
</pre> <h3>&quot;matches&quot;</h3>
<p>Matches if any of the files in &quot;files&quot; exist as children of the &quot;path&quot;</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
