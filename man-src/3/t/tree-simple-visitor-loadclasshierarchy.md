---
title: "Tree::Simple::Visitor::LoadClassHierarchy(3)"
name: "tree-simple-visitor-loadclasshierarchy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-loadclasshierarchy/"
description: "Tree::Simple::Visitor::LoadClassHierarchy – A Visitor for loading class hierarchies into a Tree::Simple hierarchy"
---

<p>Tree::Simple::Visitor::LoadClassHierarchy – A Visitor for loading class hierarchies into a Tree::Simple hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::LoadClassHierarchy;
  # create an visitor
  my $visitor = Tree::Simple::Visitor::LoadClassHierarchy-&gt;new();
  # set class as an instance, or
  $visitor-&gt;setClass($class);
  # as a package name
  $visitor-&gt;setClass("My::Class");
  # pass our visitor to the tree
  $tree-&gt;accept($visitor);
  # the $tree now mirrors the inheritance hierarchy of the $class</code></pre><h2>DESCRIPTION</h2>
<p>This visitor will traverse a class's inheritance hierarchy (through the @ISA arrays) and create a Tree::Simple hierarchy which mirrors it.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; method to customize its behavior.</dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Setting the $boolean value to true (1) will cause the node value of the $tree object passed into &quot;visit&quot; to be set with the root value found in the class hierarchy. Setting it to false (0), or not setting it, will result in the first value in the class hierarchy creating a new node level.</dd> 
<dt><b>includeMethods ($boolean)</b></dt> 
<dd>Setting the $boolean value to true (1) will cause methods to be added as a children of the class node. Setting it to false (0), or not setting it, will result in this not happening. <p><b>NOTE:</b> Methods are sorted ascii-betically before they are added to the tree. This allows a more predictable hierarchy.</p> </dd> 
<dt><b>setClass ($class)</b></dt> 
<dd>The argument $class should be either a class name or an instance, it is then used as the root from which to determine the class hierarchy.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are created, the $filter_function is passed the node value extracted from the hash prior to it being inserted into the tree being built. The $filter_function is expected to return the value desired for inclusion into the tree.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise. <p>The $tree argument which is passed to &quot;visit&quot; must be a leaf node. This is because this Visitor will create all the sub-nodes for this tree. If the tree is not a leaf, an exception is thrown. We do not require the tree to be a root though, and this Visitor will not affect any nodes above the $tree argument.</p> </dd>
</dl> <h2>TO DO</h2>
<dl> 
<dt>Improve the &quot;includeMethods&quot; functionality</dt> 
<dd>I am not sure the tree this creates is the optimal tree for this situation. It is sufficient for now, until I have more of an <i>actual</i> need for this functionality.</dd> 
<dt>Add &quot;includeFullSymbolTable&quot; functionality</dt> 
<dd>This would traverse the full symbol tables and produce a detailed tree of everything it finds. This takes a lot more work, and as I have no current need for it, it remains in the TO DO list.</dd>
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
