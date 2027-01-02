---
title: "Pod::Abstract::Tree(3)"
name: "pod-abstract-tree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-tree/"
description: "Pod::Abstract::Tree – Manage a level of Pod document tree Nodes."
---

<p>Pod::Abstract::Tree – Manage a level of Pod document tree Nodes.</p> <h2>DESCRIPTION</h2>
<p>Pod::Abstract::Tree keeps track of a set of Pod::Abstract::Node elements, and allows manipulation of that list of elements. Elements are stored in an ordered set - a single node can appear once only in a single document tree, so inserting a node at a point will also remove it from it's previous location.</p>
<p>This is an internal class to Pod::Abstract::Node, and should not generally be used externally.</p> <h2>METHODS</h2> <h3>detach</h3>
<pre> $tree-&gt;detach($node);
</pre>
<p>Unparent the $node from $tree. All other elements will be shifted to fill the empty spot.</p> <h3>push</h3>
<p>Add an element to the end of the node list.</p> <h3>pop</h3>
<p>Remove an element from the end of the node list.</p> <h3>insert_before</h3>
<pre> $tree-&gt;insert_before($target,$node);
</pre>
<p>Insert $node before $target. Both must be children of $tree</p> <h3>insert_after</h3>
<pre> $tree-&gt;insert_after($target,$node);
</pre>
<p>Insert $node after $target. Both must be children of $tree</p> <h3>unshift</h3>
<p>Remove the first node from the node list and return it.</p>
<p>Unshift takes linear time - it has to relocate every other element in id_map so that they stay in line.</p> <h3>children</h3>
<p>Returns the in-order node list.</p> <h3>index_relative</h3>
<pre> my $node = $tree-&gt;index_relative($target, $offset);
</pre>
<p>This method will return a node at an offset of $offset (which may be negative) from this tree structure. If there is no such node, undef will be returned. For example, an offset of 1 will give the following element of $node.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
