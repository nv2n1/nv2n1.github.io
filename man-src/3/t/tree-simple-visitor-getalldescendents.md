---
title: "Tree::Simple::Visitor::GetAllDescendents(3)"
name: "tree-simple-visitor-getalldescendents"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-getalldescendents/"
description: "Tree::Simple::Visitor::GetAllDescendents – A Visitor for fetching all the descendents of a Tree::Simple object"
---

<p>Tree::Simple::Visitor::GetAllDescendents – A Visitor for fetching all the descendents of a Tree::Simple object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::GetAllDescendents;
  # create an instance of our visitor
  my $visitor = Tree::Simple::Visitor::GetAllDescendents-&gt;new();
  # pass the visitor to a Tree::Simple object
  $tree-&gt;accept($visitor);
  # you can also get the descendents
  # back as an array of node values
  my @descendents = $visitor-&gt;getDescendents();
  # for more complex node objects, you can specify
  # a node filter which will be used to extract the
  # information desired from each node
  $visitor-&gt;setNodeFilter(sub {
                my ($t) = @_;
                return $t-&gt;getNodeValue()-&gt;description();
                });</code></pre><h2>DESCRIPTION</h2>
<p>Given a Tree::Simple instance this Visitor will return all the descendents recursively on down the hierarchy.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; method to customize its behavior.</dd> 
<dt><b>setTraversalMethod ($visitor)</b></dt> 
<dd>By default we will use Tree::Simple's built in depth-first (pre-order) traverse method. If however, you desire the descendents to be returned in a different ordering, this can be accomplished using a different traversal method, you can supply a $visitor object implementing that traversal type to this method (See <b>Tree::Simple::Visitor::BreadthFirstTraversal</b>, <b>Tree::Simple::Visitor::PreOrderTraversal</b> and <b>Tree::Simple::Visitor::PostOrderTraversal</b>).</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are collected. This can be used to customize output, or to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getAllDescendents</b></dt> 
<dd>This method will give back and array of descendents in depth-first order (pre-order) or in the order specified by the &quot;setTraversalMethod&quot;. If called in scalar context it will give an array reference, in list context it will return a regular array. This method is the same as calling &quot;getResults&quot;.</dd>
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
