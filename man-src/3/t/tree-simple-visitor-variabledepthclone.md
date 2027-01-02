---
title: "Tree::Simple::Visitor::VariableDepthClone(3)"
name: "tree-simple-visitor-variabledepthclone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-variabledepthclone/"
description: "Tree::Simple::Visitor::VariableDepthClone – A Visitor for cloning parts of Tree::Simple hierarchy"
---

<p>Tree::Simple::Visitor::VariableDepthClone – A Visitor for cloning parts of Tree::Simple hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::VariableDepthClone;
  # create an visitor
  my $visitor = Tree::Simple::Visitor::VariableDepthClone-&gt;new();
  $visitor-&gt;setCloneDepth(3);
  # pass our visitor to the tree
  $tree-&gt;accept($visitor);
  my $partial_tree = $visitor-&gt;getClone();</code></pre><h2>DESCRIPTION</h2>
<p>This visitor will clone</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; method to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to include the trunk of the tree in the traversal as well. This basically means it will clone the root node as well.</dd> 
<dt><b>setCloneDepth ($number)</b></dt> 
 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are cloned.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getClone</b></dt> 
<dd>This method returns the cloned partial tree.</dd>
</dl> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
