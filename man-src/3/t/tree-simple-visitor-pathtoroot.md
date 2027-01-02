---
title: "Tree::Simple::Visitor::PathToRoot(3)"
name: "tree-simple-visitor-pathtoroot"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-pathtoroot/"
description: "Tree::Simple::Visitor::PathToRoot – A Visitor for finding the path back a Tree::Simple object's root"
---

<p>Tree::Simple::Visitor::PathToRoot – A Visitor for finding the path back a Tree::Simple object's root</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::PathToRoot;
  # create an instance of our visitor
  my $visitor = Tree::Simple::Visitor::PathToRoot-&gt;new();
  # pass the visitor to a Tree::Simple object
  $tree-&gt;accept($visitor);
  # now get the accumulated path as a string
  # with the '/' character as the delimiter
  print $visitor-&gt;getPathAsString("/");
  # include the tree's trunk in your
  # output as well
  $visitor-&gt;includeTrunk();
  # for more complex node objects, you can specify
  # a node filter which will be used to extract the
  # information desired from each node
  $visitor-&gt;setNodeFilter(sub {
                my ($t) = @_;
                return $t-&gt;getNodeValue()-&gt;description();
                });
  # you can also get the path back as an array
  my @path = $visitor-&gt;getPath();</code></pre><h2>DESCRIPTION</h2>
<p>Given a Tree::Simple object, this Visitor will find the path back to the tree's root node.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;includeTrunk&quot; and &quot;setNodeFilter&quot; methods to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to collect the trunk of the tree as well.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are collected. This can be used to customize output, or to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getPath</b></dt> 
<dd>This will return the collected path as an array, or in scalar context, as an array reference.</dd> 
<dt><b>getPathAsString ($delimiter)</b></dt> 
<dd>This will return the collected path as a string with the path elements joined by a $delimiter. If no $delimiter is specified, the default (', ') will be used.</dd>
</dl> <h2>BUGS</h2>
<p>None that I am aware of. Of course, if you find a bug, let me know, and I will be sure to fix it.</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
