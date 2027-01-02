---
title: "Tree::Simple::Visitor::FindByPath(3)"
name: "tree-simple-visitor-findbypath"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-findbypath/"
description: "Tree::Simple::Visitor::FindByPath – A Visitor for finding an element in a Tree::Simple hierarchy with a path"
---

<p>Tree::Simple::Visitor::FindByPath – A Visitor for finding an element in a Tree::Simple hierarchy with a path</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::FindByPath;
  # create a visitor object
  my $visitor = Tree::Simple::Visitor::FindByPath-&gt;new();
  # set the search path for our tree
  $visitor-&gt;setSearchPath(qw(1 1.2 1.2.2));
  # pass the visitor to a tree
  $tree-&gt;accept($visitor);
  # fetch the result, which will
  # be the Tree::Simple object that
  # we have found, or undefined
  my $result = $visitor-&gt;getResult() || die "No Tree found";
  # our result's node value should match
  # the last element in our path
  print $result-&gt;getNodeValue(); # this should print 1.2.2</code></pre><h2>DESCRIPTION</h2>
<p>Given a path and Tree::Simple hierarchy, this Visitor will attempt to find the node specified by the path.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setSearchPath&quot; and &quot;setNodeFilter&quot; methods to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to include the trunk of the tree in the search as well.</dd> 
<dt><b>setSearchPath (@path)</b></dt> 
<dd>This is the path we will attempt to follow down the tree. We will do a stringified comparison of each element of the path and the current tree's node (or the value returned by the node filter if it is set).</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are collected. This can be used to customize output, or to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getResult</b></dt> 
<dd>This method will return the tree found at the specified path (set by the &quot;setSearchPath&quot; method) or &quot;undef&quot; if no tree is found.</dd> 
<dt><b>getResults</b></dt> 
<dd>This method will return the tree's that make up the path specified in &quot;setSearchPath&quot;. In the case of a failed search, this can be used to find the elements which did successfully match along the way.</dd>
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
