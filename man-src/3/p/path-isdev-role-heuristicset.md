---
title: "Path::IsDev::Role::HeuristicSet(3)"
name: "path-isdev-role-heuristicset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-heuristicset/"
description: "Path::IsDev::Role::HeuristicSet – Role for sets of Heuristics."
---

<p>Path::IsDev::Role::HeuristicSet – Role for sets of Heuristics.</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>ROLE REQUIRES</h2> <h3>&quot;modules&quot;</h3>
<p>Please provide a method that returns a list of modules that comprise heuristics.</p> <h2>METHODS</h2> <h3>&quot;matches&quot;</h3>
<p>Determine if the &quot;HeuristicSet&quot; contains a match.</p>

<pre>    if( $hs-&gt;matches( $result_object ) ) {
        # one of hs-&gt;modules() matched $result_object-&gt;path
    }
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
