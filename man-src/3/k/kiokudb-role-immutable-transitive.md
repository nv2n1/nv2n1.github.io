---
title: "KiokuDB::Role::Immutable::Transitive(3)"
name: "kiokudb-role-immutable-transitive"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-immutable-transitive/"
description: "KiokuDB::Role::Immutable::Transitive – A role for immutable objects that only point at other such objects."
---

<p>KiokuDB::Role::Immutable::Transitive – A role for immutable objects that only point at other such objects.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Role::Immutable::Transitive);</code></pre><h2>DESCRIPTION</h2>
<p>This role makes a stronger promise than KiokuDB::Role::Immutable, namely that this object and all objects it points to are immutable.</p>
<p>These objects can be freely cached as live instances, since none of the data they keep live is ever updated.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
