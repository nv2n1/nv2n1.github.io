---
title: "Tree::Node(3)"
name: "tree-node"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-node/"
description: "Tree::RedBlack::Node – Node class for Perl implementation of Red/Black tree"
---

<p>Tree::RedBlack::Node – Node class for Perl implementation of Red/Black tree</p> <h2>SYNOPSIS</h2>
<pre><code>use Tree::RedBlack; my $t = new Tree::RedBlack; $t-&gt;insert(3, 'dog'); my $node = $t-&gt;node(3); $animal = $node-&gt;val;</code></pre><h2>DESCRIPTION</h2>
<p>A Tree::RedBlack::Node object supports the following methods:</p>
<dl> 
<dt>key ()</dt> 
<dd>Key of the node. This is what the nodes are sorted by in the tree.</dd> 
<dt>val ($)</dt> 
<dd>Value of the node. Can be any perl scalar, so it could be a hash-ref, f'rinstance. This can be set directly.</dd> 
<dt>color ()</dt> 
<dd>Color of the node. 1 for &quot;red&quot;, 0 or undef for &quot;black&quot;.</dd> 
<dt>parent ()</dt> 
<dd>Parent node of this one. Returns undef for root node.</dd> 
<dt>left ()</dt> 
<dd>Left child node of this one. Returns undef for leaf nodes.</dd> 
<dt>right ()</dt> 
<dd>Right child node of this one. Returns undef for leaf nodes.</dd> 
<dt>min ()</dt> 
<dd>Returns the node with the minimal key starting from this node.</dd> 
<dt>max ()</dt> 
<dd>Returns the node with the maximal key starting from this node.</dd> 
<dt>successor ()</dt> 
<dd>Returns the node with the smallest key larger than this node's key, or this node if it is the node with the maximal key.</dd> 
<dt>predecessor ()</dt> 
<dd>Similar to successor. WARNING: NOT YET IMPLEMENTED!!</dd>
</dl>
<p>You can use these methods to write utility routines for actions on red/black trees. For instance, here's a routine which writes a tree out to disk, putting the byte offsets of the left and right child records in the record for each node.</p>

<pre>    sub dump {
      my($node, $fh) = @_;
      my($left, $right);
      my $pos = tell $fh;
      print $fh $node-&gt;color ? 'R' : 'B';
      seek($fh, 8, 1);
      print $fh $node-&gt;val;
      if ($node-&gt;left) {
        $left = dump($node-&gt;left,$fh);
      }
      if ($node-&gt;right) { 
        $right = dump($node-&gt;right,$fh);
      }
      my $end = tell $fh;
      seek($fh, $pos+1, 0);
      print $fh pack('NN', $left, $right);
      seek($fh, $end, 0);
      $pos;
    }
</pre>
<p>You would call it like this:</p>

<pre>    my $t = new Tree::RedBlack;
    ...
    open(FILE, &quot;&gt;tree.dump&quot;);
    dump($t-&gt;root,\*FILE);
    close FILE;
</pre>
<p>As another example, here's a simple routine to print a human-readable dump of the tree:</p>

<pre>    sub pretty_print {
      my($node, $fh, $lvl) = @_;
      if ($node-&gt;right) {
        pretty_print($node-&gt;right, $fh, $lvl+1);
      }
      print $fh ' 'x($lvl*3),'[', $node-&gt;color ? 'R' : 'B', ']', $node-&gt;key, &quot;\n&quot;;
      if ($node-&gt;left) {
        pretty_print($this-&gt;left, $fh, $lvl+1);
      }
    }
</pre>
<p>A cleaner way of doing this kind of thing is probably to allow sub-classing of Tree::RedBlack::Node, and then allow the Tree::RedBlack constructor to take an argument saying what class of node it should be made up out of. Hmmm...</p> <h2>AUTHOR</h2>
<p>Benjamin Holzman &lt;bholzman@earthlink.net&gt;</p> <h2>SEE ALSO</h2>
<p>Tree::RedBlack</p>
