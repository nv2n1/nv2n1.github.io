---
title: "Tree::Fast(3)"
name: "tree-fast"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-fast/"
description: "Tree::Fast – the fastest possible implementation of a tree in pure Perl"
---

<p>Tree::Fast – the fastest possible implementation of a tree in pure Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tree = Tree::Fast-&gt;new( 'root' );
  my $child = Tree::Fast-&gt;new( 'child' );
  $tree-&gt;add_child( {}, $child );
  $tree-&gt;add_child( { at =&gt; 0 }, Tree::Fast-&gt;new( 'first child' ) );
  $tree-&gt;add_child( { at =&gt; -1 }, Tree::Fast-&gt;new( 'last child' ) );
  my @children = $tree-&gt;children;
  my @some_children = $tree-&gt;children( 0, 2 );
  $tree-&gt;remove_child( 0 );
  my @nodes = $tree-&gt;traverse( $tree-&gt;POST_ORDER );
  my $traversal = $tree-&gt;traverse( $tree-&gt;POST_ORDER );
  while ( my $node = $traversal-&gt;() ) {
      # Do something with $node here
  }
  my $clone = $tree-&gt;clone;
  my $mirror = $tree-&gt;clone-&gt;mirror;</code></pre><h2>DESCRIPTION</h2>
<p>This is meant to be the core implementation for Tree, stripped down as much as possible. There is no error-checking, bounds-checking, event-handling, convenience methods, or anything else of the sort. If you want something fuller-featured, please look at Tree, which is a wrapper around Tree::Fast.</p> <h2>METHODS</h2> <h3>Constructors</h3> <h3>new([$value])</h3>
<p>Here, [] indicate an optional parameter.</p>
<p>This will return a &quot;Tree::Fast&quot; object. It will accept one parameter which, if passed, will become the <i>value</i> (accessible by value()). All other parameters will be ignored.</p>
<p>If you call &quot;$tree-&gt;new([$value])&quot;, it will instead call clone(), then set the <i>value</i> of the clone to $value.</p> <h3><b>clone()</b></h3>
<p>This will return a clone of $tree. The clone will be a root tree, but all children will be cloned.</p>
<p>If you call &quot;Tree::Fast-&gt;clone([$value])&quot;, it will instead call new().</p>
<p><b>NOTE:</b> the value is merely a shallow copy. This means that all references will be kept.</p> <h3>Behaviors</h3> <h3>add_child($options, @nodes)</h3>
<p>This will add all the @nodes as children of $tree. $options is a required hashref that specifies options for add_child(). The optional parameters are:</p>
<dl> 
<dt>•</dt> 
<dd>at <p>This specifies the index to add @nodes at. If specified, this will be passed into <b>splice()</b>. The only exceptions are if this is 0, it will act as an <b>unshift()</b>. If it is unset or undefined, it will act as a <b>push()</b>.</p> </dd>
</dl> <h3>remove_child($options, @nodes)</h3>
<p>This will remove all the @nodes from the children of $tree. You can either pass in the actual child object you wish to remove, the index of the child you wish to remove, or a combination of both.</p>
<p>$options is a required hashref that specifies parameters for <b>remove_child()</b>. Currently, no parameters are used.</p> <h3><b>mirror()</b></h3>
<p>This will modify the tree such that it is a mirror of what it was before. This means that the order of all children is reversed.</p>
<p><b>NOTE</b>: This is a destructive action. It <i>will</i> modify the tree's internal structure. If you wish to get a mirror, yet keep the original tree intact, use &quot;my $mirror = $tree-&gt;clone-&gt;mirror&quot;.</p> <h3>traverse( [$order] )</h3>
<p>Here, [] indicate an optional parameter.</p>
<p>When called in list context (&quot;my @traversal = $tree-&gt;traverse()&quot;), this will return a list of the nodes in the given traversal order. When called in scalar context (&quot;my $traversal = $tree-&gt;traverse()&quot;), this will return a closure that will, over successive calls, iterate over the nodes in the given traversal order. When finished it will return false.</p>
<p>The default traversal order is pre-order.</p>
<p>The various traversal orders do the following steps:</p>
<ul> <li>Pre-order <p>This will return the node, then the first sub tree in pre-order traversal, then the next sub tree, etc.</p> <p>Use &quot;$tree-&gt;PRE_ORDER&quot; as the $order.</p> </li> <li>Post-order <p>This will return the each sub-tree in post-order traversal, then the node.</p> <p>Use &quot;$tree-&gt;POST_ORDER&quot; as the $order.</p> </li> <li>Level-order <p>This will return the node, then the all children of the node, then all grandchildren of the node, etc.</p> <p>Use &quot;$tree-&gt;LEVEL_ORDER&quot; as the $order.</p> </li>
</ul> <h3>Accessors</h3> <h3><b>parent()</b></h3>
<p>This will return the parent of $tree.</p> <h3>children( [ $idx, [$idx, ..] ] )</h3>
<p>Here, [] indicate optional parameters.</p>
<p>This will return the children of $tree. If called in list context, it will return all the children. If called in scalar context, it will return the number of children.</p>
<p>You may optionally pass in a list of indices to retrieve. This will return the children in the order you asked for them. This is very much like an arrayslice.</p> <h3><b>value()</b></h3>
<p>This will return the value stored in the node.</p> <h3>set_value([$value])</h3>
<p>Here, [] indicate an optional parameter.</p>
<p>This will set the <i>value</i> stored in the node to $value, then return $self.</p>
<p>If $value is not provided, undef is used.</p> <h3><b>meta()</b></h3>
<p>This will return a hashref that can be used to store whatever metadata the client wishes to store. For example, Tree::Persist::DB uses this to store database row ids.</p>
<p>It is recommended that you store your metadata in a subhashref and not in the top-level metadata hashref, keyed by your package name. Tree::Persist does this, using a unique key for each persistence layer associated with that tree. This will help prevent clobbering of metadata.</p> <h2>NULL TREE</h2>
<p>If you call &quot;$self-&gt;parent&quot; on a root node, it will return a Tree::Null object. This is an implementation of the Null Object pattern optimized for usage with Tree::Fast. It will evaluate as false in every case (using <i>overload</i>) and all methods called on it will return a Tree::Null object.</p> <h3>Notes</h3>
<ul> <li>Tree::Null does <b>not</b> inherit from anything. This is so that all the methods will go through AUTOLOAD vs. the actual method.</li> <li>However, calling <b>isa()</b> on a Tree::Null object will report that it is-a any object that is either Tree or in the Tree:: hierarchy.</li> <li>The Tree::Null object is a singleton.</li> <li>The Tree::Null object <i>is</i> defined, though. I couldn't find a way to make it evaluate as undefined. That may be a good thing.</li>
</ul> <h2>CODE COVERAGE</h2>
<p>Please see the relevant sections of Tree.</p> <h2>SUPPORT</h2>
<p>Please see the relevant sections of Tree.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>•</dt> 
<dd>Stevan Little for writing Tree::Simple, upon which Tree is based.</dd>
</dl> <h2>AUTHORS</h2>
<p>Rob Kinyon &lt;rob.kinyon@iinteractive.com&gt;</p>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p>
<p>Thanks to Infinity Interactive for generously donating our time.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
