---
title: "Tree::Simple::Visitor::Sort(3)"
name: "tree-simple-visitor-sort"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-sort/"
description: "Tree::Simple::Visitor::Sort – A Visitor for sorting a Tree::Simple object hierarchy"
---

<p>Tree::Simple::Visitor::Sort – A Visitor for sorting a Tree::Simple object hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::Sort;
  # create a visitor object
  my $visitor = Tree::Simple::Visitor::Sort-&gt;new();
  $tree-&gt;accept($visitor);
  # the tree is now sorted ascii-betically
  # set the sort function to
  # use a numeric comparison
  $visitor-&gt;setSortFunction($visitor-&gt;NUMERIC);
  $tree-&gt;accept($visitor);
  # the tree is now sorted numerically
  # set a custom sort function
  $visitor-&gt;setSortFunction(sub {
        my ($left, $right) = @_;
        lc($left-&gt;getNodeValue()-&gt;{name}) cmp lc($right-&gt;getNodeValue()-&gt;{name});
  });
  $tree-&gt;accept($visitor);
  # the tree's node are now sorted appropriately</code></pre><h2>DESCRIPTION</h2>
<p>This implements a recursive multi-level sort of a Tree::Simple hierarchy. I think this deserves some more explanation, and the best way to do that is visually.</p>
<p>Given the tree:</p>

<pre>    1
        1.3
        1.2
            1.2.2
            1.2.1
        1.1
    4
        4.1
    2
        2.1
    3
        3.3
        3.2
        3.1
</pre>
<p>A normal sort would produce the following tree:</p>

<pre>    1
        1.1
        1.2
            1.2.1
            1.2.2
        1.3
    2
        2.1
    3
        3.1
        3.2
        3.3
    4
        4.1
</pre>
<p>A sort using the built-in REVERSE sort function would produce the following tree:</p>

<pre>    4
        4.1
    3
        3.3
        3.2
        3.1
    2
        2.1
    1
        1.3
        1.2
            1.2.2
            1.2.1
        1.1
</pre>
<p>As you can see, no node is moved up or down from it's current depth, but sorted with it's siblings. Flexible customized sorting is possible within this framework, however, this cannot be used for tree-balancing or anything as complex as that.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; and &quot;setSortFunction&quot; methods to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to include the trunk of the tree in the sort as well.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as it's $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are sorted. This can be used to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>setSortFunction ($sort_function)</b></dt> 
<dd>This method accepts a CODE reference as it's $sort_function argument and throws an exception if it is not a code reference. The $sort_function is used by perl's builtin &quot;sort&quot; routine to sort each level of the tree. The $sort_function is passed two Tree::Simple objects, and must return 1 (greater than), 0 (equal to) or -1 (less than). The sort function will override and bypass any node filters which have been applied (see &quot;setNodeFilter&quot; method above), they cannot be used together. <p>Several pre-built sort functions are provided. All of these functions assume that calling &quot;getNodeValue&quot; on the Tree::Simple object will return a suitable sortable value.</p> </dd>
</dl> <dl> 
<dt>REVERSE</dt> 
<dd>This is the reverse of the normal sort using &quot;cmp&quot;.</dd> 
<dt>NUMERIC</dt> 
<dd>This uses the numeric comparison operator &quot;&lt;=&gt;&quot; to sort.</dd> 
<dt>REVERSE_NUMERIC</dt> 
<dd>The reverse of the above.</dd> 
<dt>ALPHABETICAL</dt> 
<dd>This lowercases the node value before using &quot;cmp&quot; to sort. This results in a true alphabetical sorting.</dd> 
<dt>REVERSE_ALPHABETICAL</dt> 
<dd>The reverse of the above.</dd>
</dl> <p>If you need to implement one of these sorting routines, but need special handling of your Tree::Simple objects (such as would be done with a node filter), I suggest you read the source code and copy and modify your own sort routine. If it is requested enough I will provide this feature in future versions, but for now I am not sure there is a large need.</p> <dl> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise. <p>It should be noted that this is a <i>destructive</i> action, since the sort happens <i>in place</i> and does not produce a copy of the tree.</p> </dd>
</dl> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Thanks to Vitor Mori for the idea and much of the code for this Visitor.</dt> 

</dl> <h2>AUTHORS</h2>
<p>Vitor Mori, &lt;vvvv767@hotmail.com&gt;</p>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Vitor Mori &amp; Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
