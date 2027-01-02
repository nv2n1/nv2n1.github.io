---
title: "Path::IsDev::Role::HeuristicSet::Simple(3)"
name: "path-isdev-role-heuristicset-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-heuristicset-simple/"
description: "Path::IsDev::Role::HeuristicSet::Simple – Simple excludes/includes set"
---

<p>Path::IsDev::Role::HeuristicSet::Simple – Simple excludes/includes set</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>ROLE REQUIRES</h2> <h3>&quot;heuristics&quot;</h3>
<p>Consuming classes must provide this method, and return a list of shorthand Heuristics.</p>

<pre>    sub heuristics {
        return qw( MYMETA )
    }
</pre> <h3>&quot;negative_heuristics&quot;</h3>
<p>Consuming classes must provide this method, and return a list of shorthand Negative Heuristics.</p>

<pre>    sub negative_heuristics {
        return qw( IsDev::IgnoreFile )
    }
</pre> <h2>METHODS</h2> <h3>&quot;modules&quot;</h3>
<p>Returns the list of fully qualified module names that comprise this heuristic.</p>
<p>expands results from &quot;-&gt;heuristics&quot; and &quot;-&gt;negative_heuristics&quot;, with negative ones preceding positive.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
