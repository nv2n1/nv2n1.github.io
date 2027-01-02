---
title: "Paranoid::Data::AVLTree(3)"
name: "paranoid-data-avltree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-data-avltree/"
description: "Paranoid::Data::AVLTree – AVL-Balanced Tree Class"
---

<p>Paranoid::Data::AVLTree – AVL-Balanced Tree Class</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Data/AVLTree.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    # Preferred use
    tie %tree, 'Paranoid::Data::AVLTree';
    # Or, purely as an object
    $tree   = new Paranoid::Data::AVLTree;
    $count  = $tree-&gt;count;
    $height = $tree-&gt;height;
    @keys   = $tree-&gt;nodeKeys;
    $rv     = $tree-&gt;nodeExists($key):
    $val    = $tree-&gt;fetchVal($key);
    $rv     = $tree-&gt;addPair($key, $value);
    $rv     = $tree-&gt;delNode($key);
    $rv     = $tree-&gt;purgeNodes;
    $tree-&gt;dumpKeys;
    $tree-&gt;profile(1);
    %stats = $tree-&gt;stats;
    $rv = $tree-&gt;save2File($filename);
    $rv = $tree-&gt;loadFromFile($filename);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an AVL-balance tree implementation, that can work both as an independent object or as a tied hash. Future versions will include methods to allow for simple spooling to and from disk.</p>
<p><b>NOTE:</b> while these objects do support assignment of any arbitrary value to each node, spooling to and from files only supports the use of scalar values. Any object/code references, globs, or nested data structures will not survive save/load functionality.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $tree   = new Paranoid::Data::AVLTree;
</pre>
<p>This creates a new tree object.</p> <h3>profile</h3>
<pre>    $rv     = $obj-&gt;profile(1);
    $rv     = $obj-&gt;profile(0);
</pre>
<p>This method enables or disables performance profiling, which can provide some basic statistics on internal operations. Whenever profiling is enabled the counters are reset.</p> <h3>stats</h3>
<pre>    %stats = $obj-&gt;stats;
</pre>
<p>This method returns a hash of various performance counters. The contents of the hash at this time consists of the following:</p>

<pre>    key         purpose
    ------------------------------------------------
    insertions  number of node insertions
    deletions   number of node deletions
    rebalances  number of rebalances triggered
    rotations   number of branch rotations triggered
</pre> <h3>count</h3>
<pre>    $count  = $tree-&gt;count;
</pre>
<p>This method returns a count of all the nodes in the tree.</p> <h3>height</h3>
<pre>    $height = $tree-&gt;height;
</pre>
<p>This method returns the height of the tree.</p> <h3>nodeKeys</h3>
<pre>    @keys   = $tree-&gt;nodeKeys;
</pre>
<p>This method returns a list of all keys for all nodes in the tree.</p> <h3>nodeExists</h3>
<pre>    $rv     = $tree-&gt;nodeExists($key):
</pre>
<p>This method returns a boolean value indicating whether a node exists wtih a matching key.</p> <h3>fetchVal</h3>
<pre>    $val    = $tree-&gt;fetchVal($key);
</pre>
<p>This method returns the associated value for the passed key. Like hashes, it will return undef for nonexistant keys.</p> <h3>addPair</h3>
<pre>    $rv     = $tree-&gt;addPair($key, $value);
</pre>
<p>This method adds the requested key/value pair, or updates an existing node with the same key. It will return a boolean false if the key is an invalid value.</p> <h3>delNode</h3>
<pre>    $rv     = $tree-&gt;delNode($key);
</pre>
<p>This method deletes the specified node if it exists. It will return boolean false should no matching node exist.</p> <h3>purgeNodes</h3>
<pre>    $rv     = $tree-&gt;purgeNodes;
</pre>
<p>This purges all nodes from the tree.</p> <h3>dumpKeys</h3>
<pre>    $tree-&gt;dumpKeys;
</pre>
<p>This method exists purely for diagnostic purposes. It dumps a formatted tree structure to <b>STDERR</b> showing all keys in the tree, along with the relative branch height and balance of every node, along with what side of the tree each node is attached.</p> <h3>save2File</h3>
<pre>    $rv = $tree-&gt;save2File($filename);
</pre>
<p>This method saves the current contents of the AVL Tree to the specified file. It attempts to save the nodes in an order which minimizes the number of rotations when read to maximize loading performance.</p> <h3>loadFromFile</h3>
<pre>    $rv = $tree-&gt;loadFromFile($filename);
</pre>
<p>This method loads the contents of the named file into memory. It does only the most rudimentary validation of records upon loading. Note that the current contents of the AVL Tree is purged prior to loading to ensure the contents after loading reflect precisely what is in the file. That said, if there is any kind of file corruption in the middle of the file, it can mean the AVL Tree is only partially loaded after a failed attempt.</p> <h3>TIE METHODS</h3>
<p>These methods aren't intended for direct use, but to support tied hashes.</p>
<p><i>CLEAR</i></p>
<p><i>DELETE</i></p>
<p><i>EXISTS</i></p>
<p><i>FETCH</i></p>
<p><i>FIRSTKEY</i></p>
<p><i>NEXTKEY</i></p>
<p><i>SCALAR</i></p>
<p><i>STORE</i></p>
<p><i>TIEHASH</i></p>
<p><i>UNTIE</i></p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Data::AVLTree::AVLNode</dd>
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
