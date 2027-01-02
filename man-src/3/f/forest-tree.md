---
title: "Forest::Tree(3)"
name: "forest-tree"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree/"
description: "Forest::Tree – An n-ary tree"
---

<p>Forest::Tree – An n-ary tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use Forest::Tree;
  my $t = Forest::Tree-&gt;new(
      node     =&gt; 1,
      children =&gt; [
          Forest::Tree-&gt;new(
              node     =&gt; 1.1,
              children =&gt; [
                  Forest::Tree-&gt;new(node =&gt; 1.1.1),
                  Forest::Tree-&gt;new(node =&gt; 1.1.2),
                  Forest::Tree-&gt;new(node =&gt; 1.1.3),
              ]
          ),
          Forest::Tree-&gt;new(node =&gt; 1.2),
          Forest::Tree-&gt;new(
              node     =&gt; 1.3,
              children =&gt; [
                  Forest::Tree-&gt;new(node =&gt; 1.3.1),
                  Forest::Tree-&gt;new(node =&gt; 1.3.2),
              ]
          ),
      ]
  );
  $t-&gt;traverse(sub {
      my $t = shift;
      print(('    ' x $t-&gt;depth) . ($t-&gt;node || '\undef') . "\n");
  });</code></pre><h2>DESCRIPTION</h2>
<p>This module is a basic n-ary tree, it provides most of the functionality of Tree::Simple, whatever is missing will be added eventually.</p>
<p>This class inherits from Forest::Tree::Pure&gt;, but all shared methods and attributes are documented in both classes.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>node</i></dt> 
 
<dt><i>uid</i></dt> 
 
<dt><i>parent</i></dt> 

</dl> <dl> 
<dt><b>parent</b></dt> 
 
<dt><b>_set_parent</b></dt> 
 
<dt><b>has_parent</b></dt> 
 
<dt><b>clear_parent</b></dt> 

</dl> 
<dl> 
<dt><i>children</i></dt> 

</dl> <dl> 
<dt><b>get_child_at ($index)</b></dt> 
<dd>Return the child at this position. (zero-base index)</dd> 
<dt><b>child_count</b></dt> 
<dd>Returns the number of children this tree has</dd>
</dl> 
<dl> 
<dt><i>size</i></dt> 

</dl> <dl> 
<dt><b>size</b></dt> 
 
<dt><b>has_size</b></dt> 
 
<dt><b>clear_size</b></dt> 

</dl> 
<dl> 
<dt><i>height</i></dt> 

</dl> <dl> 
<dt><b>height</b></dt> 
 
<dt><b>has_height</b></dt> 
 
<dt><b>clear_height</b></dt> 

</dl>  <h2>METHODS</h2>
<dl> 
<dt><b>is_root</b></dt> 
<dd>True if the current tree has no parent</dd> 
<dt><b>is_leaf</b></dt> 
<dd>True if the current tree has no children</dd> 
<dt><b>depth</b></dt> 
<dd>Return the depth of this tree. Root has a depth of -1</dd> 
<dt><b>add_child ($child)</b></dt> 
 
<dt><b>add_children (@children)</b></dt> 
<dd>Add a new child. The $child must be a &quot;Forest::Tree&quot;</dd> 
<dt><b>insert_child_at ($index, </b><b>$child</b><b>)</b></dt> 
<dd>Insert a child at this position. (zero-base index)</dd> 
<dt><b>remove_child_at ($index)</b></dt> 
<dd>Remove the child at this position. (zero-base index)</dd> 
<dt><b>traverse (\&amp;func)</b></dt> 
<dd>Takes a reference to a subroutine and traverses the tree applying this subroutine to every descendant.</dd> 
<dt><b>siblings</b></dt> 
<dd>Returns an array reference of all siblings (not including us)</dd> 
<dt><b>to_pure_tree</b></dt> 
<dd>Invokes &quot;reconstruct_with_class&quot; with Forest::Tree::Pure.</dd> 
<dt><b>to_mutable_tree</b></dt> 
<dd>Returns the invocant (without cloning).</dd> 
<dt><b>clone</b></dt> 
<dd>See &quot;clone&quot; in Forest::Tree::Pure. <p>This variant will <b>not</b> clone the parent, but return a clone of the subtree that is detached.</p> </dd> 
<dt><b>get_index_in_siblings</b></dt> 
<dd>Returns the index of the tree in the list of children. <p>Equivalent to calling &quot;$tree-&quot;parent-&gt;get_child_index($tree)&gt;.</p> <p>Returns -1 if the node has no parent (the root node).</p> </dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
