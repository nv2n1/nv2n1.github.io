---
title: "Tree::RedBlack(3)"
name: "tree-redblack"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-redblack/"
description: "Tree::RedBlack – Perl implementation of Red/Black tree, a type of balanced tree."
---

<p>Tree::RedBlack – Perl implementation of Red/Black tree, a type of balanced tree.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::RedBlack;
  
  my $t = new Tree::RedBlack;
  $t-&gt;insert(3, 'cat');
  $t-&gt;insert(4, 'dog');
  my $v = $t-&gt;find(4);
  my $min = $t-&gt;min;
  my $max = $t-&gt;max;
  $t-&gt;delete(3);
  $t-&gt;print;</code></pre><h2>DESCRIPTION</h2>
<p>This is a perl implementation of the Red/Black tree algorithm found in the book &quot;Algorithms&quot;, by Cormen, Leiserson &amp; Rivest (more commonly known as &quot;CLR&quot; or &quot;The White Book&quot;). A Red/Black tree is a binary tree which remains &quot;balanced&quot;- that is, the longest length from root to a node is at most one more than the shortest such length. It is fairly efficient; no operation takes more than O(lg(n)) time.</p>
<p>A Tree::RedBlack object supports the following methods:</p>
<dl> 
<dt>new ()</dt> 
<dd>Creates a new RedBlack tree object.</dd> 
<dt>root ()</dt> 
<dd>Returns the root node of the tree. Note that this will either be undef if no nodes have been added to the tree, or a Tree::RedBlack::Node object. See the Tree::RedBlack::Node manual page for details on the Node object.</dd> 
<dt>cmp (&amp;)</dt> 
<dd>Use this method to set a comparator subroutine. The tree defaults to lexical comparisons. This subroutine should be just like a comparator subroutine to sort, except that it doesn't do the $a, $b trick; the two elements to compare will just be the first two items on the stack.</dd> 
<dt>insert ($;$)</dt> 
<dd>Adds a new node to the tree. The first argument is the key of the node, the second is its value. If a node with that key already exists, its value is replaced with the given value and the old value is returned. Otherwise, undef is returned.</dd> 
<dt>delete ($)</dt> 
<dd>The argument should be either a node object to delete or the key of a node object to delete. WARNING!!! THIS STILL HAS BUGS!!!</dd> 
<dt>find ($)</dt> 
<dd>Searches the tree to find the node with the given key. Returns the value of that node, or undef if a node with that key isn't found. Note, in particular, that you can't tell the difference between finding a node with value undef and not finding a node at all. If you want to determine if a node with a given key exists, use the node method, below.</dd> 
<dt>node ($)</dt> 
<dd>Searches the tree to find the node with the given key. Returns that node object if it is found, undef otherwise. The node object is a Tree::RedBlack::Node object.</dd> 
<dt>min ()</dt> 
<dd>Returns the node with the minimal key.</dd> 
<dt>max ()</dt> 
<dd>Returns the node with the maximal key.</dd>
</dl> <h2>AUTHOR</h2>
<p>Benjamin Holzman &lt;bholzman@earthlink.net&gt;</p> <h2>SEE ALSO</h2>
<p>Tree::RedBlack::Node</p>
