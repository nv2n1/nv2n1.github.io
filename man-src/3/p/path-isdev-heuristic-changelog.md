---
title: "Path::IsDev::Heuristic::Changelog(3)"
name: "path-isdev-heuristic-changelog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristic-changelog/"
description: "Path::IsDev::Heuristic::Changelog – Determine if a path contains a Changelog (or similar)"
---

<p>Path::IsDev::Heuristic::Changelog – Determine if a path contains a Changelog (or similar)</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>DESCRIPTION</h2>
<p>This heuristic matches any case variation of &quot;Changes&quot; or &quot;Changelog&quot;, including any files of that name with a suffix.</p>
<p>e.g.:</p>

<pre>    Changes
    CHANGES
    Changes.mkdn
</pre>
<p>etc.</p> <h2>METHODS</h2> <h3>&quot;basename_regexp&quot;</h3>
<p>Indicators for this heuristic is the existence of a file such as:</p>

<pre>    Changes             (i)
    Changes.anyext      (i)
    Changelog           (i)
    Changelog.anyext    (i)
</pre> <h3>&quot;matches&quot;</h3>
<p>Returns a match if any child of &quot;path&quot; exists matching the regexp &quot;basename_regexp&quot;</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
