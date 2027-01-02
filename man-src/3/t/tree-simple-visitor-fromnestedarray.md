---
title: "Tree::Simple::Visitor::FromNestedArray(3)"
name: "tree-simple-visitor-fromnestedarray"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-fromnestedarray/"
description: "Tree::Simple::Visitor::FromNestedArray – A Visitor for creating Tree::Simple objects from nested array trees."
---

<p>Tree::Simple::Visitor::FromNestedArray – A Visitor for creating Tree::Simple objects from nested array trees.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::FromNestedArray;
  my $visitor = Tree::Simple::Visitor::FromNestedArray-&gt;new();
  # given this nested array tree
  my $array_tree = [
                    'Root', [
                        'Child1', [
                                'GrandChild1',
                                'GrandChild2'
                                ],
                        'Child2'
                        ]
                    ];
  # set the array tree we
  # are going to convert
  $visitor-&gt;setArrayTree($array_tree);
  $tree-&gt;accept($visitor);
  # this then creates the equivalent Tree::Simple object:
  # Tree::Simple-&gt;new("Root")
  #     -&gt;addChildren(
  #         Tree::Simple-&gt;new("Child1")
  #             -&gt;addChildren(
  #                 Tree::Simple-&gt;new("GrandChild1"),
  #                 Tree::Simple-&gt;new("GrandChild2")
  #             ),
  #         Tree::Simple-&gt;new("Child2"),
  #     );</code></pre><h2>DESCRIPTION</h2>
<p>Given a tree constructed from nested arrays, this Visitor will create the equivalent Tree::Simple hierarchy.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot;, &quot;includTrunk&quot; and &quot;setArrayTree&quot; methods to customize its behavior.</dd> 
<dt><b>includTrunk ($boolean)</b></dt> 
<dd>Setting the $boolean value to true (1) will cause the node value of the $tree object passed into &quot;visit&quot; to be set with the root value found in the $array_tree. Setting it to false (0), or not setting it, will result in the first value in the $array_tree creating a new node level.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are created, the $filter_function is passed the node value extracted from the array prior to it being inserted into the tree being built. The $filter_function is expected to return the value desired for inclusion into the tree.</dd> 
<dt><b>setArrayTree ($array_tree)</b></dt> 
<dd>This method is used to set the $array_tree that our Tree::Simple hierarchy will be constructed from. It must be in the following form:  <pre>  [
    'Root', [
        'Child1', [
              'GrandChild1',
              'GrandChild2'
              ],
        'Child2'
      ]
  ]
    </pre> <p>Basically each element in the array is considered a node, unless it is an array reference, in which case it is interpreted as containing the children of the node created from the previous element in the array.</p> <p>The tree is validated prior being accepted, if it fails validation an exception will be thrown. The rules are as follows;</p> </dd>
</dl> <dl> 
<dt>The array tree must not be empty.</dt> 
<dd>It makes not sense to create a tree out of nothing, so it is assumed that this is a sign of something wrong.</dd> 
<dt>All nodes of the array tree must not be array references.</dt> 
<dd>The root node is validated against this in this function, but all subsequent nodes are checked as the tree is built. Any nodes found to be array references are rejected and an exception is thrown. If you desire your node values to be array references, you can use the node filtering mechanism to achieve this as the node is filtered <i>after</i> it is validated.</dd> 
<dt>The array tree must be a single rooted tree.</dt> 
<dd>If there is a second element in the array tree, it is assumed to be the children of the root, and therefore must be in the form of an array reference.</dd>
</dl> 
<dl> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd>
</dl> <h2>BUGS</h2>
<p>None that I am aware of. Of course, if you find a bug, let me know, and I will be sure to fix it.</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
