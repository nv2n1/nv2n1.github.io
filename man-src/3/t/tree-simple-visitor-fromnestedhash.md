---
title: "Tree::Simple::Visitor::FromNestedHash(3)"
name: "tree-simple-visitor-fromnestedhash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-fromnestedhash/"
description: "Tree::Simple::Visitor::FromNestedHash – A Visitor for creating Tree::Simple objects from nested hash trees."
---

<p>Tree::Simple::Visitor::FromNestedHash – A Visitor for creating Tree::Simple objects from nested hash trees.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::FromNestedHash;
  my $visitor = Tree::Simple::Visitor::FromNestedHash-&gt;new();
  # given this nested hash tree
  my $hash_tree = {
                Root =&gt; {
                        Child1 =&gt; {
                                GrandChild1 =&gt; {},
                                GrandChild2 =&gt; {}
                                },
                        Child2 =&gt; {}
                        }
                };
  # set the array tree we
  # are going to convert
  $visitor-&gt;setHashTree($hash_tree);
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
<p>Given a tree constructed from nested hashes, this Visitor will create the equivalent Tree::Simple hierarchy.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; methods to customize its behavior.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are created, the $filter_function is passed the node value extracted from the hash prior to it being inserted into the tree being built. The $filter_function is expected to return the value desired for inclusion into the tree.</dd> 
<dt><b>setHashTree ($hash_tree)</b></dt> 
<dd>This method is used to set the $hash_tree that our Tree::Simple hierarchy will be constructed from. It must be in the following form:  <pre>  {
    Root =&gt; {
          Child1 =&gt; {
                  GrandChild1 =&gt; {},
                  GrandChild2 =&gt; {}
                  },
          Child2 =&gt; {}
          }
  }
    </pre> <p>Basically each key in the hash is considered a node, values are ignored unless it is a hash reference with at least one key in it, in which case it is interpreted as containing the children of the node created from the key.</p> <p>The tree is validated prior being accepted, if it fails validation an exception will be thrown. The rules are as follows;</p> </dd>
</dl> <dl> 
<dt>The hash tree must not be empty.</dt> 
<dd>It makes not sense to create a tree out of nothing, so it is assumed that this is a sign of something wrong.</dd> 
<dt>The hash tree must be a single rooted tree.</dt> 
<dd>The hash tree should have only one key in the first level. If it has more than one, then it is not a single rooted tree.</dd>
</dl> <p><b>NOTE:</b> Hash keys are sorted ascii-betically before being added to the tree, this results in a somewhat more predictable hierarchy.</p> <dl> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise.</dd>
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
