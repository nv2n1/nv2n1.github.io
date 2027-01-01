---
title: "skiplist(3)"
name: "skiplist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skiplist/"
description: "struct::skiplist – Create and manipulate skiplists"
---

<p>struct::skiplist – Create and manipulate skiplists</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::skiplist ?1.4?</p><p>skiplistName option ?arg arg ...?</p><p>skiplistName delete node ?node...?</p><p>skiplistName destroy</p><p>skiplistName insert key value</p><p>skiplistName search node ?-key key?</p><p>skiplistName size</p><p>skiplistName walk cmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::struct::skiplist</b> command creates a new skiplist object with an associated global Tcl command whose name is <i>skiplistName</i>. This command may be used to invoke various operations on the skiplist. It has the following general form:</p>
<dl> 
<dt><b>skiplistName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>Skip lists are an alternative data structure to binary trees. They can be used to maintain ordered lists over any sequence of insertions and deletions. Skip lists use randomness to achieve probabilistic balancing, and as a result the algorithms for insertion and deletion in skip lists are much simpler and faster than those for binary trees.</p>
<p>To read more about skip lists see Pugh, William. <i>Skip lists: a probabilistic alternative to balanced trees</i> In: Communications of the ACM, June 1990, 33(6) 668-676.</p>
<p>Currently, the key can be either a number or a string, and comparisons are performed with the built in greater than operator. The following commands are possible for skiplist objects:</p>
<dl> 
<dt><i>skiplistName</i> <b>delete</b> <i>node</i> ?<i>node</i>...?</dt> 
<dd>Remove the specified nodes from the skiplist.</dd> 
<dt><i>skiplistName</i> <b>destroy</b></dt> 
<dd>Destroy the skiplist, including its storage space and associated command.</dd> 
<dt><i>skiplistName</i> <b>insert</b> <i>key value</i></dt> 
<dd>Insert a node with the given <i>key</i> and <i>value</i> into the skiplist. If a node with that key already exists, then the that node's value is updated and its node level is returned. Otherwise a new node is created and 0 is returned.</dd> 
<dt><i>skiplistName</i> <b>search</b> <i>node</i> ?<b>-key</b> <i>key</i>?</dt> 
<dd>Search for a given key in a skiplist. If not found then 0 is returned. If found, then a two element list of 1 followed by the node's value is retuned.</dd> 
<dt><i>skiplistName</i> <b>size</b></dt> 
<dd>Return a count of the number of nodes in the skiplist.</dd> 
<dt><i>skiplistName</i> <b>walk</b> <i>cmd</i></dt> 
<dd>Walk the skiplist from the first node to the last. At each node, the command <i>cmd</i> will be evaluated with the key and value of the current node appended.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: skiplist</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>skiplist</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2000 Keith Vetter
</pre>
