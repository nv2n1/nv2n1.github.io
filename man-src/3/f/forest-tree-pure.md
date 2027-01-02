---
title: "Forest::Tree::Pure(3)"
name: "forest-tree-pure"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-pure/"
description: "Forest::Tree::Pure – An n-ary tree"
---

<p>Forest::Tree::Pure – An n-ary tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use Forest::Tree;
  my $t = Forest::Tree::Pure-&gt;new(
      node     =&gt; 1,
      children =&gt; [
          Forest::Tree::Pure-&gt;new(
              node     =&gt; 1.1,
              children =&gt; [
                  Forest::Tree::Pure-&gt;new(node =&gt; 1.1.1),
                  Forest::Tree::Pure-&gt;new(node =&gt; 1.1.2),
                  Forest::Tree::Pure-&gt;new(node =&gt; 1.1.3),
              ]
          ),
          Forest::Tree::Pure-&gt;new(node =&gt; 1.2),
          Forest::Tree::Pure-&gt;new(
              node     =&gt; 1.3,
              children =&gt; [
                  Forest::Tree::Pure-&gt;new(node =&gt; 1.3.1),
                  Forest::Tree::Pure-&gt;new(node =&gt; 1.3.2),
              ]
          ),
      ]
  );
  $t-&gt;traverse(sub {
      my $t = shift;
      print(('    ' x $t-&gt;depth) . ($t-&gt;node || '\undef') . "\n");
  });</code></pre><h2>DESCRIPTION</h2>
<p>This module is a base class for Forest::Tree providing functionality for immutable trees.</p>
<p>It can be used independently for trees that require sharing of children between parents.</p>
<p>There is no single authoritative parent (no upward links at all), and changing of data is not supported.</p>
<p>This class is appropriate when many tree roots share the same children (e.g. in a versioned tree).</p>
<p>This class is strictly a DAG, wheras Forest::Tree produces a graph with back references</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>node</i></dt> 
 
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

</dl> 
<dl> 
<dt><i>height</i></dt> 

</dl> <dl> 
<dt><b>height</b></dt> 
 
<dt><b>has_height</b></dt> 

</dl>  <h2>METHODS</h2>
<dl> 
<dt><b>is_leaf</b></dt> 
<dd>True if the current tree has no children</dd> 
<dt><b>traverse (\&amp;func)</b></dt> 
<dd>Takes a reference to a subroutine and traverses the tree applying this subroutine to every descendant. (But not the root)</dd> 
<dt><b>visit (&amp;func)</b></dt> 
<dd>Traverse the entire tree, including the root.</dd> 
<dt><b>fmap_cont (&amp;func)</b></dt> 
<dd>A CPS form of &quot;visit&quot; that lets you control when and how data flows from the children. <p>It takes a callback in the form:</p>  <pre>    sub {
        my ( $tree, $cont, @args ) = @_;
        ...
    }
    </pre> <p>and $cont is a code ref that when invoked will apply that same function to the children of $tree.</p> <p>This allows you to do things like computing the sum of all the node values in a tree, for instance:</p>  <pre>    use List::Util qw(sum);
    my $sum = $tree-&gt;fmap_cont(sub {
        my ( $tree, $cont ) = @_;
        return sum( $tree-&gt;node, $cont-&gt;() );
    });
    </pre> <p>And also allows one to stop traversal at a given point.</p> </dd> 
<dt><b>add_children (@children)</b></dt> 
 
<dt><b>add_child ($child)</b></dt> 
<dd>Create a new tree node with the children appended. <p>The children must inherit &quot;Forest::Tree::Pure&quot;</p> <p>Note that this method does <b>not</b> mutate the tree, instead it clones and returns a tree with the augmented list of children.</p> </dd> 
<dt><b>insert_child_at ($index, </b><b>$child</b><b>)</b></dt> 
<dd>Insert a child at this position. (zero-base index) <p>Returns a derived tree with overridden children.</p> </dd> 
<dt><b>set_child_at ($index, </b><b>$child</b><b>)</b></dt> 
<dd>Replaces the child at $index with $child.</dd> 
<dt><b>remove_child_at ($index)</b></dt> 
<dd>Remove the child at this position. (zero-base index) <p>Returns a derived tree with overridden children.</p> </dd> 
<dt><b>locate (@path)</b></dt> 
<dd>Find a child using a path of child indexes. These two examples return the same object:  <pre>    $tree-&gt;get_child_at(0)-&gt;get_child_at(1)-&gt;get_child_at(0);
    $tree-&gt;locate(0, 1, 0);
    </pre> </dd> 
<dt><b>descend (@path)</b></dt> 
<dd>Like &quot;lookup&quot; except that it returns every object in the path, not just the leaf.</dd> 
<dt>&quot;transform (\@path, $method, @args)&quot;</dt> 
<dd>Performs a lookup on @path, applies the method $method with @args to the located node, and clones the path to the parent returning a derived tree. <p>This method is also implemented in Forest::Tree by mutating the tree in place and returning the original tree, so the same transformations should work on both pure trees and mutable ones.</p> <p>This code:</p>  <pre>    my $new = $root-&gt;transform([ 1, 3 ], insert_child_at =&gt; 3, $new_child);
    </pre> <p>will locate the child at the path &quot;[ 1, 3 ]&quot;, call &quot;insert_child_at&quot; on it, creating a new version of &quot;[ 1, 3 ]&quot;, and then return a cloned version of &quot;[ 1 ]&quot; and the root node recursively, such that $new appears to be a mutated $root.</p> </dd> 
<dt>set_node $new</dt> 
<dd>Returns a clone of the tree node with the node value changed.</dd> 
<dt>&quot;replace $arg&quot;</dt> 
<dd>Returns the argument. This is useful when used with &quot;transform&quot;.</dd> 
<dt><b>clone</b></dt> 
<dd>Provided by MooseX::Clone. <p>Deeply clones the entire tree.</p> <p>Subclasses should use MooseX::Clone traits to specify the correct cloning behavior for additional attributes if cloning is used.</p> </dd> 
<dt><b>reconstruct_with_class </b><b>$class</b><b></b></dt> 
<dd>Recursively recreates the tree by passing constructor arguments to $class. <p>Does not use &quot;clone&quot;.</p> </dd> 
<dt><b>to_mutable_tree</b></dt> 
<dd>Invokes &quot;reconstruct_with_class&quot; with Forest::Tree as the argument.</dd> 
<dt><b>to_pure_tree</b></dt> 
<dd>Returns the invocant.</dd> 
<dt><b>get_child_index ($child)</b></dt> 
<dd>Returns the index of $child in &quot;children&quot; or undef if it isn't a child of the current tree.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
