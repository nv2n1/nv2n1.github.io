---
title: "KiokuDB::Role::Immutable(3)"
name: "kiokudb-role-immutable"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-immutable/"
description: "KiokuDB::Role::Immutable – A role for objects that are never updated."
---

<p>KiokuDB::Role::Immutable – A role for objects that are never updated.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Role::Immutable);</code></pre><h2>DESCRIPTION</h2>
<p>This is a role for objects that are never updated after they are inserted to the database.</p>
<p>The object will be skipped entirely on all update/store operations unless it is being collapsed for the first time, and its child objects will <b>not</b> be updated unless they are found while collapsing another object.</p>
<p>This means that:</p>

<pre>    my $immutable = $kiokudb-&gt;lookup($id);
    $immutable-&gt;child-&gt;name(&quot;foo&quot;);
    $kiokudb-&gt;update($immutable);
</pre>
<p>will not work, you need to update the child directly:</p>

<pre>    $kiokudb-&gt;update($immutable-&gt;child);
</pre> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
