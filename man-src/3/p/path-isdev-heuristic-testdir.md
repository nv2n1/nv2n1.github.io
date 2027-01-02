---
title: "Path::IsDev::Heuristic::TestDir(3)"
name: "path-isdev-heuristic-testdir"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristic-testdir/"
description: "Path::IsDev::Heuristic::TestDir – Determine if a path contains a t/ or xt/ directory"
---

<p>Path::IsDev::Heuristic::TestDir – Determine if a path contains a t/ or xt/ directory</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;dirs&quot;</h3>
<p>Directories relevant to this heuristic:</p>

<pre>    t/
    xt/
</pre> <h3>&quot;matches&quot;</h3>
<pre>    if ( $heuristic-&gt;matches( $result_object ) ) {
        # one of the directories in -&gt;dirs exists
    }
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
