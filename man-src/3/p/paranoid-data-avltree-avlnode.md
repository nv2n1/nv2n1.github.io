---
title: "Paranoid::Data::AVLTree::AVLNode(3)"
name: "paranoid-data-avltree-avlnode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-data-avltree-avlnode/"
description: "Paranoid::Data::AVLTree::AVLNode – AVL Tree Node Object Class"
---

<p>Paranoid::Data::AVLTree::AVLNode – AVL Tree Node Object Class</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Data/AVLTree/AVLNode.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $node   = Paranoid::Data::AVLTree::AVLNode-&gt;new($key, $val);
    $key    = $node-&gt;key;
    $val    = $node-&gt;val;
    $rv     = $node-&gt;setVal($val);
    $ref    = $node-&gt;right;
    $rv     = $node-&gt;setRight($node);
    $ref    = $node-&gt;left;
    $rv     = $node-&gt;setLeft($node);
    $rv     = $node-&gt;incrRHeight;
    $rv     = $node-&gt;incrLHeight;
    $rv     = $node-&gt;addRHeight($n);
    $rv     = $node-&gt;addLHeight($n);
    $rv     = $node-&gt;decrRHeight;
    $rv     = $node-&gt;decrLHeight;
    $balance = $node-&gt;balance;
    $count  = $node-&gt;count;
    $height = $node-&gt;height;
    $height = $node-&gt;rHeight;
    $height = $node-&gt;lHeight;
    $rv     = $node-&gt;updtHeights;
    @crefs  = $node-&gt;children;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the core data objects that comprise an AVL-balanced tree.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $node   = Paranoid::Data::AVLTree::AVLNode-&gt;new($key, $val);
</pre>
<p>This method creates a new AVLNode object. Like hashes, the key must be defined, but it cannot be a zero-length string. In those cases, this method will return undef.</p> <h3>key</h3>
<pre>    $key    = $node-&gt;key;
</pre>
<p>This method returns the key for the node.</p> <h3>val</h3>
<pre>    $val    = $node-&gt;val;
</pre>
<p>This method returns the associated value for the node. It can be undef.</p> <h3>setVal</h3>
<pre>    $rv     = $node-&gt;setVal($val);
</pre>
<p>This method sets the assocated value for the node.</p> <h3>right</h3>
<pre>    $ref    = $node-&gt;right;
</pre>
<p>This method retrieves a reference to the next right-side node in the branch, if any.</p> <h3>setRight</h3>
<pre>    $rv     = $node-&gt;setRight($node);
</pre>
<p>This method sets/removes the reference to the next right-side node in the branch.</p> <h3>left</h3>
<pre>    $ref    = $node-&gt;left;
</pre>
<p>This method retrieves a reference to the next left-side node in the branch, if any.</p> <h3>setLeft</h3>
<pre>    $rv     = $node-&gt;setLeft($node);
</pre>
<p>This method sets/removes the reference to the next left-side node in the branch.</p> <h3>incrRHeight</h3>
<pre>    $rv     = $node-&gt;incrRHeight;
</pre>
<p>This method increments the height counter for the ride-side sub-branch.</p> <h3>incrLHeight</h3>
<pre>    $rv     = $node-&gt;incrLHeight;
</pre>
<p>This method increments the height counter for the left-side sub-branch.</p> <h3>addRHeight</h3>
<pre>    $rv     = $node-&gt;addRHeight($n);
</pre>
<p>This method adds the passed value to the height counter for the right-side sub-branch.</p> <h3>addLHeight</h3>
<pre>    $rv     = $node-&gt;addLHeight($n);
</pre>
<p>This method adds the passed value to the height counter for the left-side sub-branch.</p> <h3>decrRHeight</h3>
<pre>    $rv     = $node-&gt;decrRHeight;
</pre>
<p>This method decrements the height counter for the right-side sub-branch.</p> <h3>decrLHeight</h3>
<pre>    $rv     = $node-&gt;decrLHeight;
</pre>
<p>This method decrements the height counter for the left-side sub-branch.</p> <h3>balance</h3>
<pre>    $balance = $node-&gt;balance;
</pre>
<p>This returns the node balance, which is a relative indidcator of the disparity in heights of the right &amp; left sub-branches. A negative number denotes a longer left-side branch, zero means equal sub-branch heights, and a positive integer denotes a longer right-side branch.</p> <h3>count</h3>
<pre>    $count  = $node-&gt;count;
</pre>
<p>This method returns the count of nodes, including all nodes in linked sub-branches.</p> <h3>height</h3>
<pre>    $height = $node-&gt;height;
</pre>
<p>This method returns the longest height of the node and any attached sub-branches.</p> <h3>rHeight</h3>
<pre>    $height = $node-&gt;rHeight;
</pre>
<p>This method returns the height of the right-side sub-branch, or zero if there is no linked branch.</p> <h3>lHeight</h3>
<pre>    $height = $node-&gt;lHeight;
</pre>
<p>This method returns the height of the left-side sub-branch, or zero if there is no linked branch.</p> <h3>updtHeights</h3>
<pre>    $rv     = $node-&gt;updtHeights;
</pre>
<p>This method performs a brute force recalculation of all attached sub-branches.</p> <h3>children</h3>
<pre>    @crefs  = $node-&gt;children;
</pre>
<p>This returns references to the next nodes in any attadhed sub-branches.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
