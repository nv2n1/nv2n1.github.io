---
title: "Tree::Simple::Visitor::ToNestedArray(3)"
name: "tree-simple-visitor-tonestedarray"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-tonestedarray/"
description: "Tree::Simple::Visitor::ToNestedArray – A Visitor for creating nested array trees from Tree::Simple objects."
---

<p>Tree::Simple::Visitor::ToNestedArray – A Visitor for creating nested array trees from Tree::Simple objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::ToNestedArray;
  my $visitor = Tree::Simple::Visitor::ToNestedArray-&gt;new();
  # given this Tree::Simple tree
  my $tree = Tree::Simple-&gt;new("Root")
                -&gt;addChildren(
                    Tree::Simple-&gt;new("Child1")
                        -&gt;addChildren(
                            Tree::Simple-&gt;new("GrandChild1"),
                            Tree::Simple-&gt;new("GrandChild2")
                        ),
                    Tree::Simple-&gt;new("Child2"),
                );
  # include the trunk (Root)
  $visitor-&gt;includeTrunk(1);
  # visit the tree
  $tree-&gt;accept($visitor);
  my $array_tree = $visitor-&gt;getResults();
  # this then creates the equivalent nested array tree:
  # [
  # 'Root', [
  #     'Child1', [
  #             'GrandChild1',
  #             'GrandChild2'
  #             ],
  #     'Child2'
  #     ]
  # ]
  # if you don't include the trunk (Root) then ...
  $tree-&gt;accept($visitor);
  my $array_tree = $visitor-&gt;getResults();
  # this then creates the following nested array tree:
  # [
  #   'Child1', [
  #           'GrandChild1',
  #           'GrandChild2'
  #           ],
  #   'Child2'
  # ]</code></pre><h2>DESCRIPTION</h2>
<p>Given a tree constructed from a Tree::Simple hierarchy, this Visitor will create the equivalent tree of nested arrays.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; and &quot;includTrunk&quot; methods to customize its behavior.</dd> 
<dt><b>includTrunk ($boolean)</b></dt> 
<dd>Setting the $boolean value to true (1) will cause the node value of the tree's root to be included in the nested array output, setting it to false will do the opposite.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are placed into the array tree. The $filter_function is passed a Tree::Simple object, and is expected to return the value desired for inclusion into the array tree.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by Tree::Simple's &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd> 
<dt><b>getResults</b></dt> 
<dd>This method will return the array tree constructed.</dd>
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
