---
title: "Tree::Simple::Visitor::PreOrderTraversal(3)"
name: "tree-simple-visitor-preordertraversal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-preordertraversal/"
description: "Tree::Simple::Visitor::PreOrderTraversal – A Visitor for pre-order traversal a Tree::Simple hierarchy"
---

<p>Tree::Simple::Visitor::PreOrderTraversal – A Visitor for pre-order traversal a Tree::Simple hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::PreOrderTraversal;
  # create an visitor
  my $visitor = Tree::Simple::Visitor::PreOrderTraversal-&gt;new();
  # pass our visitor to the tree
  $tree-&gt;accept($visitor);
  # print our results
  print join ", " =&gt; $visitor-&gt;getResults();
  # this will print this:
  #   1 1.1 1.1.1 1.2 2 2.1 3 3.1
  # assuming your tree is like this:
  #   1
  #     1.1
  #       1.1.1
  #     1.2
  #   2
  #     2.1
  #   3
  #     3.1</code></pre><h2>DESCRIPTION</h2>
<p>Pre-order traversal is a depth-first traversal method in which the sub-tree's are processed <i>after</i> the parent. It is essentially a wrapper around the base Tree::Simple::Visitor class, and is a separate module here for completeness. (If you have a post-order, you should have a pre-order too).</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; method to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to include the trunk of the tree in the traversal as well.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are collected. This can be used to customize output, or to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getResults</b></dt> 
<dd>This method returns the accumulated results of the application of the node filter to the tree.</dd>
</dl> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
