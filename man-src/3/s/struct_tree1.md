---
title: "struct_tree1(3)"
name: "struct_tree1"
section: "3"
letter: "s"
url: "/docs/linux/man/3-struct_tree1/"
description: "struct::tree_v1 – Create and manipulate tree objects"
---

<p>struct::tree_v1 – Create and manipulate tree objects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::tree ?1.2.3?</p><p>treeName option ?arg arg ...?</p><p>treeName append node ?-key key? value</p><p>treeName children node</p><p>treeName cut node</p><p>treeName delete node ?node ...?</p><p>treeName depth node</p><p>treeName destroy</p><p>treeName exists node</p><p>treeName get node ?-key key?</p><p>treeName getall node</p><p>treeName keys node</p><p>treeName keyexists node ?-key key?</p><p>treeName index node</p><p>treeName insert parent index ?child ?child ...??</p><p>treeName isleaf node</p><p>treeName lappend node ?-key key? value</p><p>treeName move parent index node ?node ...?</p><p>treeName next node</p><p>treeName numchildren node</p><p>treeName parent node</p><p>treeName previous node</p><p>treeName set node ?-key key? ?value?</p><p>treeName size ?node?</p><p>treeName splice parent from ?to? ?child?</p><p>treeName swap node1 node2</p><p>treeName unset node ?-key key?</p><p>treeName walk node ?-order order? ?-type type? -command cmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::struct::tree</b> command creates a new tree object with an associated global Tcl command whose name is <i>treeName</i>. This command may be used to invoke various operations on the tree. It has the following general form:</p>
<dl> 
<dt><b>treeName</b> <b>option</b> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>A tree is a collection of named elements, called nodes, one of which is distinguished as a root, along with a relation (&quot;parenthood&quot;) that places a hierarchical structure on the nodes. (Data Structures and Algorithms; Aho, Hopcroft and Ullman; Addison-Wesley, 1987). In addition to maintaining the node relationships, this tree implementation allows any number of keyed values to be associated with each node.</p>
<p>The element names can be arbitrary strings.</p>
<p>A tree is thus similar to an array, but with three important differences:</p>
<dl> 
<dt>[1]</dt> 
<dd>Trees are accessed through an object command, whereas arrays are accessed as variables. (This means trees cannot be local to a procedure.)</dd> 
<dt>[2]</dt> 
<dd>Trees have a hierarchical structure, whereas an array is just an unordered collection.</dd> 
<dt>[3]</dt> 
<dd>Each node of a tree has a separate collection of attributes and values. This is like an array where every value is a dictionary.</dd>
</dl>
<p>The following commands are possible for tree objects:</p>
<dl> 
<dt><i>treeName</i> <b>append</b> <i>node</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> to one of the keyed values associated with an node. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>treeName</i> <b>children</b> <i>node</i></dt> 
<dd>Return a list of the children of <i>node</i>.</dd> 
<dt><i>treeName</i> <b>cut</b> <i>node</i></dt> 
<dd>Removes the node specified by <i>node</i> from the tree, but not its children. The children of <i>node</i> are made children of the parent of the <i>node</i>, at the index at which <i>node</i> was located.</dd> 
<dt><i>treeName</i> <b>delete</b> <i>node</i> ?<i>node</i> ...?</dt> 
<dd>Removes the specified nodes from the tree. All of the nodes' children will be removed as well to prevent orphaned nodes.</dd> 
<dt><i>treeName</i> <b>depth</b> <i>node</i></dt> 
<dd>Return the number of steps from node <i>node</i> to the root node.</dd> 
<dt><i>treeName</i> <b>destroy</b></dt> 
<dd>Destroy the tree, including its storage space and associated command.</dd> 
<dt><i>treeName</i> <b>exists</b> <i>node</i></dt> 
<dd>Returns true if the specified node exists in the tree.</dd> 
<dt><i>treeName</i> <b>get</b> <i>node</i> ?<b>-key</b> <i>key</i>?</dt> 
<dd>Return the value associated with the key <i>key</i> for the node <i>node</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>treeName</i> <b>getall</b> <i>node</i></dt> 
<dd>Returns a serialized list of key/value pairs (suitable for use with [<b>array set</b>]) for the <i>node</i>.</dd> 
<dt><i>treeName</i> <b>keys</b> <i>node</i></dt> 
<dd>Returns a list of keys for the <i>node</i>.</dd> 
<dt><i>treeName</i> <b>keyexists</b> <i>node</i> ?-key <i>key</i>?</dt> 
<dd>Return true if the specified <i>key</i> exists for the <i>node</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>treeName</i> <b>index</b> <i>node</i></dt> 
<dd>Returns the index of <i>node</i> in its parent's list of children. For example, if a node has <i>nodeFoo</i>, <i>nodeBar</i>, and <i>nodeBaz</i> as children, in that order, the index of <i>nodeBar</i> is 1.</dd> 
<dt><i>treeName</i> <b>insert</b> <i>parent</i> <i>index</i> ?<i>child</i> ?<i>child</i> ...??</dt> 
<dd>Insert one or more nodes into the tree as children of the node <i>parent</i>. The nodes will be added in the order they are given. If <i>parent</i> is <b>root</b>, it refers to the root of the tree. The new nodes will be added to the <i>parent</i> node's child list at the index given by <i>index</i>. The <i>index</i> can be <b>end</b> in which case the new nodes will be added after the current last child. <p>If any of the specified children already exist in <i>treeName</i>, those nodes will be moved from their original location to the new location indicated by this command.</p> <p>If no <i>child</i> is specified, a single node will be added, and a name will be generated for the new node. The generated name is of the form <i>node</i><b>x</b>, where <b>x</b> is a number. If names are specified they must neither contain whitespace nor colons (&quot;:&quot;).</p> <p>The return result from this command is a list of nodes added.</p> </dd> 
<dt><i>treeName</i> <b>isleaf</b> <i>node</i></dt> 
<dd>Returns true if <i>node</i> is a leaf of the tree (if <i>node</i> has no children), false otherwise.</dd> 
<dt><i>treeName</i> <b>lappend</b> <i>node</i> ?-key <i>key</i>? <i>value</i></dt> 
<dd>Appends a <i>value</i> (as a list) to one of the keyed values associated with an <i>node</i>. If no <i>key</i> is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>treeName</i> <b>move</b> <i>parent</i> <i>index</i> <i>node</i> ?<i>node</i> ...?</dt> 
<dd>Make the specified nodes children of <i>parent</i>, inserting them into the parent's child list at the index given by <i>index</i>. Note that the command will take all nodes out of the tree before inserting them under the new parent, and that it determines the position to place them into after the removal, before the re-insertion. This behaviour is important when it comes to moving one or more nodes to a different index without changing their parent node.</dd> 
<dt><i>treeName</i> <b>next</b> <i>node</i></dt> 
<dd>Return the right sibling of <i>node</i>, or the empty string if <i>node</i> was the last child of its parent.</dd> 
<dt><i>treeName</i> <b>numchildren</b> <i>node</i></dt> 
<dd>Return the number of immediate children of <i>node</i>.</dd> 
<dt><i>treeName</i> <b>parent</b> <i>node</i></dt> 
<dd>Return the parent of <i>node</i>.</dd> 
<dt><i>treeName</i> <b>previous</b> <i>node</i></dt> 
<dd>Return the left sibling of <i>node</i>, or the empty string if <i>node</i> was the first child of its parent.</dd> 
<dt><i>treeName</i> <b>set</b> <i>node</i> ?<b>-key</b> <i>key</i>? ?<i>value</i>?</dt> 
<dd>Set or get one of the keyed values associated with a node. If no key is specified, the key <b>data</b> is assumed. Each node that is added to a tree has the value &quot;&quot; assigned to the key <b>data</b> automatically. A node may have any number of keyed values associated with it. If <i>value</i> is not specified, this command returns the current value assigned to the key; if <i>value</i> is specified, this command assigns that value to the key.</dd> 
<dt><i>treeName</i> <b>size</b> ?<i>node</i>?</dt> 
<dd>Return a count of the number of descendants of the node <i>node</i>; if no node is specified, <b>root</b> is assumed.</dd> 
<dt><i>treeName</i> <b>splice</b> <i>parent</i> <i>from</i> ?<i>to</i>? ?<i>child</i>?</dt> 
<dd>Insert a node named <i>child</i> into the tree as a child of the node <i>parent</i>. If <i>parent</i> is <b>root</b>, it refers to the root of the tree. The new node will be added to the parent node's child list at the index given by <i>from</i>. The children of <i>parent</i> which are in the range of the indices <i>from</i> and <i>to</i> are made children of <i>child</i>. If the value of <i>to</i> is not specified it defaults to <b>end</b>. If no name is given for <i>child</i>, a name will be generated for the new node. The generated name is of the form <i>node</i><b>x</b>, where <b>x</b> is a number. The return result from this command is the name of the new node.</dd> 
<dt><i>treeName</i> <b>swap</b> <i>node1</i> <i>node2</i></dt> 
<dd>Swap the position of <i>node1</i> and <i>node2</i> in the tree.</dd> 
<dt><i>treeName</i> <b>unset</b> <i>node</i> ?<b>-key</b> <i>key</i>?</dt> 
<dd>Removes a keyed value from the node <i>node</i>. If no key is specified, the key <b>data</b> is assumed.</dd> 
<dt><i>treeName</i> <b>walk</b> <i>node</i> ?<b>-order</b> <i>order</i>? ?<b>-type</b> <i>type</i>? <b>-command</b> <i>cmd</i></dt> 
<dd>Perform a breadth-first or depth-first walk of the tree starting at the node <i>node</i>. The type of walk, breadth-first or depth-first, is determined by the value of <i>type</i>; <b>bfs</b> indicates breadth-first, <b>dfs</b> indicates depth-first. Depth-first is the default. The order of the walk, pre-, post-, both- or in-order is determined by the value of <i>order</i>; <b>pre</b> indicates pre-order, <b>post</b> indicates post-order, <b>both</b> indicates both-order and <b>in</b> indicates in-order. Pre-order is the default. <p>Pre-order walking means that a parent node is visited before any of its children. For example, a breadth-first search starting from the root will visit the root, followed by all of the root's children, followed by all of the root's grandchildren. Post-order walking means that a parent node is visited after any of its children. Both-order walking means that a parent node is visited before <i>and</i> after any of its children. In-order walking means that a parent node is visited after its first child and before the second. This is a generalization of in-order walking for binary trees and will do the right thing if a binary is walked. The combination of a breadth-first walk with in-order is illegal.</p> <p>As the walk progresses, the command <i>cmd</i> will be evaluated at each node. Percent substitution will be performed on <i>cmd</i> before evaluation, just as in a <b>bind</b> script. The following substitutions are recognized:</p> </dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>Insert the literal % character.</dd> 
<dt><b>%t</b></dt> 
<dd>Name of the tree object.</dd> 
<dt><b>%n</b></dt> 
<dd>Name of the current node.</dd> 
<dt><b>%a</b></dt> 
<dd>Name of the action occurring; one of <b>enter</b>, <b>leave</b>, or <b>visit</b>. <b>enter</b> actions occur during pre-order walks; <b>leave</b> actions occur during post-order walks; <b>visit</b> actions occur during in-order walks. In a both-order walk, the command will be evaluated twice for each node; the action is <b>enter</b> for the first evaluation, and <b>leave</b> for the second.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: tree</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>tree</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
