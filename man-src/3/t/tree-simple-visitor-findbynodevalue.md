---
title: "Tree::Simple::Visitor::FindByNodeValue(3)"
name: "tree-simple-visitor-findbynodevalue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-findbynodevalue/"
description: "Tree::Simple::Visitor::FindByNodeValue – A Visitor for finding an element in a Tree::Simple hierarchy by node value"
---

<p>Tree::Simple::Visitor::FindByNodeValue – A Visitor for finding an element in a Tree::Simple hierarchy by node value</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::FindByNodeValue;
  # create a visitor object
  my $visitor = Tree::Simple::Visitor::FindByNodeValue-&gt;new();
  # set the search path for our tree
  $visitor-&gt;searchForNodeValue("My Tree Node");
  # pass the visitor to a tree
  $tree-&gt;accept($visitor);
  # fetch the result, which will
  # be the Tree::Simple object that
  # we have found, or undefined
  my $result = $visitor-&gt;getResult() || die "No Tree found";</code></pre><h2>DESCRIPTION</h2>
<p>Given a node value and Tree::Simple hierarchy, this Visitor will attempt to find the node with the same node value.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot;, &quot;setTraversalMethod&quot;, &quot;includeTrunk&quot; and &quot;searchForNodeValue&quot; methods to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to include the trunk of the tree in the search as well.</dd> 
<dt><b>setTraversalMethod ($visitor)</b></dt> 
<dd>By default we will use the Tree::Simple built in depth-first (pre-order) traverse method. If however, you desire the tree to be search in a different ordering, this can be accomplished using a different traversal method, you can supply a $visitor object implementing that traversal type to this method (See <b>Tree::Simple::Visitor::BreadthFirstTraversal</b>, <b>Tree::Simple::Visitor::PreOrderTraversal</b> and <b>Tree::Simple::Visitor::PostOrderTraversal</b>).</dd> 
<dt><b>searchForNodeValue ($node_value)</b></dt> 
<dd>This is the node value we will attempt to find within the tree.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to further check the tree nodes as they are searched and so can be used to customize search behavior. For instance, you could to check against the node value as well as some other criteria. The filter function should accept a single argument, which is the current Tree::Simple object and return either true (1) on success, or false (0) on failure.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getResult</b></dt> 
<dd>This method will return the tree found with the specified node value (set by the &quot;searchForNodeValue&quot; method) or &quot;undef&quot; if no tree is found.</dd>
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
