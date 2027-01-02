---
title: "Path::IsDev::Heuristic::VCS::Git(3)"
name: "path-isdev-heuristic-vcs-git"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristic-vcs-git/"
description: "Path::IsDev::Heuristic::VCS::Git – Determine if a path contains a .git repository"
---

<p>Path::IsDev::Heuristic::VCS::Git – Determine if a path contains a .git repository</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;dirs&quot;</h3>
<p>Directories relevant to this heuristic:</p>

<pre>    .git
</pre> <h3>&quot;matches&quot;</h3>
<p>Return a match if any children of &quot;path&quot; exist called &quot;.git&quot; and are directories</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
