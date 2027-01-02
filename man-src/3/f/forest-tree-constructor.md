---
title: "Forest::Tree::Constructor(3)"
name: "forest-tree-constructor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-constructor/"
description: "Forest::Tree::Constructor – An abstract role for tree factories"
---

<p>Forest::Tree::Constructor – An abstract role for tree factories</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(Forest::Tree::Constructor);
    sub tree_class { ... }
    sub foo {
        $self-&gt;create_new_subtree( ... )
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role provides the &quot;create_new_subtree&quot; method as required by Forest::Tree::Builder and Forest::Tree::Loader/Forest::Tree::Reader.</p>
<p>See Forest::Tree::Builder for the reccomended usage.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
