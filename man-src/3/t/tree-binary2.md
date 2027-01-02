---
title: "Tree::Binary2(3)"
name: "tree-binary2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-binary2/"
description: "Tree::Binary2 – An implementation of a binary tree"
---

<p>Tree::Binary2 – An implementation of a binary tree</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tree = Tree::Binary2-&gt;new( 'root' );
  my $left = Tree::Binary2-&gt;new( 'left' );
  $tree-&gt;left( $left );
  my $right = Tree::Binary2-&gt;new( 'left' );
  $tree-&gt;right( $right );
  my $right_child = $tree-&gt;right;
  $tree-&gt;right( undef ); # Unset the right child.
  my @nodes = $tree-&gt;traverse( $tree-&gt;POST_ORDER );
  my $traversal = $tree-&gt;traverse( $tree-&gt;IN_ORDER );
  while ( my $node = $traversal-&gt;() ) {
      # Do something with $node here
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of a binary tree. This class inherits from Tree, which is an N-ary tree implemenation. Because of this, this class actually provides an implementation of a complete binary tree vs. a sparse binary tree. The empty nodes are instances of Tree::Null, which is described in Tree. This should have no effect on your usage of this class.</p> <h2>METHODS</h2>
<p>In addition to the methods provided by Tree, the following items are provided or overriden.</p>
<ul> <li>left([$child]) / right([$child]) <p>These access the left and right children, respectively. They are mutators, which means that their behavior changes depending on if you pass in a value.</p> <p>If you do not pass in any parameters, then it will act as a getter for the specific child, return the child (if set) or undef (if not).</p> <p>If you pass in a child, it will act as a setter for the specific child, setting the child to the passed-in value and returning the $tree. (Thus, this method chains.)</p> <p>If you wish to unset the child, do &quot;$tree&gt;left( undef );&quot;</p> </li> <li>children() <p>This will return the children of the tree.</p> <p><b>NOTE:</b> There will be two children, always. Tree::Binary2 implements a complete binary tree, filling in missing children with Tree::Null objects. (Please see Tree::Fast for more information on Tree::Null.)</p> </li> <li><b>traverse( [$order] )</b> <p>When called in list context (&quot;my @traversal = $tree-&gt;traverse()&quot;), this will return a list of the nodes in the given traversal order. When called in scalar context (&quot;my $traversal = $tree-&gt;traverse()&quot;), this will return a closure that will, over successive calls, iterate over the nodes in the given traversal order. When finished it will return false.</p> <p>The default traversal order is pre-order.</p> <p>In addition to the traversal orders provided by Tree, Tree::Binary2 provides in-order traversals.</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>In-order <p>This will return the result of an in-order traversal on the left node (if any), then the node, then the result of an in-order traversal on the right node (if any).</p> </dd>
</dl> 
<p><b>NOTE:</b> You have access to all the methods provided by Tree, but it is not recommended that you use many of them, unless you know what you're doing. This list includes add_child() and remove_child().</p> <h2>TODO</h2>
<ul> <li>Make in-order closure traversal work iteratively</li> <li>Make post-order closure traversal work iteratively</li>
</ul> <h2>CODE COVERAGE</h2>
<p>Please see the relevant sections of Tree.</p> <h2>SUPPORT</h2>
<p>Please see the relevant sections of Tree.</p> <h2>AUTHORS</h2>
<p>Rob Kinyon &lt;rob.kinyon@iinteractive.com&gt;</p>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p>
<p>Thanks to Infinity Interactive for generously donating our time.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
