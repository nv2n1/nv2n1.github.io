---
title: "disjointset(3)"
name: "disjointset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-disjointset/"
description: "struct::disjointset – Disjoint set data structure"
---

<p>struct::disjointset – Disjoint set data structure</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require struct::disjointset ?1.2?</p><p>::struct::disjointset disjointsetName</p><p>disjointsetName option ?arg arg ...?</p><p>disjointsetName add-element item</p><p>disjointsetName add-partition elements</p><p>disjointsetName partitions</p><p>disjointsetName num-partitions</p><p>disjointsetName equal a b</p><p>disjointsetName merge a b</p><p>disjointsetName find e</p><p>disjointsetName exemplars</p><p>disjointsetName find-exemplar e</p><p>disjointsetName destroy</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides <i>disjoint sets</i>. An alternative name for this kind of structure is <i>merge-find</i>.</p>
<p>Normally when dealing with sets and their elements the question is &quot;Is this element E contained in this set S?&quot;, with both E and S known.</p>
<p>Here the question is &quot;Which of several sets contains the element E?&quot;. I.e. while the element is known, the set is not, and we wish to find it quickly. It is not quite the inverse of the original question, but close. Another operation which is often wanted is that of quickly merging two sets into one, with the result still fast for finding elements. Hence the alternative term <i>merge-find</i> for this.</p>
<p>Why now is this named a <i>disjoint-set</i> ? Because another way of describing the whole situation is that we have</p>
<ul> <li>a finite <i>set</i> S, containing</li> <li>a number of <i>elements</i> E, split into</li> <li>a set of <i>partitions</i> P. The latter term applies, because the intersection of each pair P, P' of partitions is empty, with the union of all partitions covering the whole set.</li> <li>An alternative name for the <i>partitions</i> would be <i>equvalence classes</i>, and all elements in the same class are considered as equal.</li>
</ul>
<p>Here is a pictorial representation of the concepts listed above:</p> <pre>	+-----------------+ The outer lines are the boundaries of the set S.
	|           /     | The inner regions delineated by the skewed lines
	|  *       /   *  | are the partitions P. The *'s denote the elements
	|      *  / \     | E in the set, each in a single partition, their
	|*       /   \    | equivalence class.
	|       /  *  \   |
	|      / *   /    |
	| *   /\  * /     |
	|    /  \  /      |
	|   /    \/  *    |
	|  / *    \       |
	| /     *  \      |
	+-----------------+
</pre> <p>For more information see <i>http://en.wikipedia.org/wiki/Disjoint_set_data_structure</i>.</p> <h2>API</h2>
<p>The package exports a single command, <b>::struct::disjointset</b>. All functionality provided here can be reached through a subcommand of this command.</p>
<dl> 
<dt><b>::struct::disjointset</b> <i>disjointsetName</i></dt> 
<dd>Creates a new disjoint set object with an associated global Tcl command whose name is <i>disjointsetName</i>. This command may be used to invoke various operations on the disjointset. It has the following general form:</dd>
</dl> <dl> 
<dt><i>disjointsetName</i> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd>The <b>option</b> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for disjointset objects:</dd>
</dl> <dl> 
<dt><i>disjointsetName</i> <b>add-element</b> <i>item</i></dt> 
<dd>Creates a new partition in the specified disjoint set, and fills it with the single item <i>item</i>. The command maintains the integrity of the disjoint set, i.e. it verifies that none of the <i>elements</i> are already part of the disjoint set and throws an error otherwise. <p>The result of this method is the empty string.</p> <p>This method runs in constant time.</p> </dd> 
<dt><i>disjointsetName</i> <b>add-partition</b> <i>elements</i></dt> 
<dd>Creates a new partition in specified disjoint set, and fills it with the values found in the set of <i>elements</i>. The command maintains the integrity of the disjoint set, i.e. it verifies that none of the <i>elements</i> are already part of the disjoint set and throws an error otherwise. <p>The result of the command is the empty string.</p> <p>This method runs in time proportional to the size of <i>elements</i>].</p> </dd> 
<dt><i>disjointsetName</i> <b>partitions</b></dt> 
<dd>Returns the set of partitions the named disjoint set currently consists of. The form of the result is a list of lists; the inner lists contain the elements of the partitions. <p>This method runs in time O(N*alpha(N)), where N is the number of elements in the disjoint set and alpha is the inverse Ackermann function.</p> </dd> 
<dt><i>disjointsetName</i> <b>num-partitions</b></dt> 
<dd>Returns the number of partitions the named disjoint set currently consists of. <p>This method runs in constant time.</p> </dd> 
<dt><i>disjointsetName</i> <b>equal</b> <i>a</i> <i>b</i></dt> 
<dd>Determines if the two elements <i>a</i> and <i>b</i> of the disjoint set belong to the same partition. The result of the method is a boolean value, <b>True</b> if the two elements are contained in the same partition, and <b>False</b> otherwise. <p>An error will be thrown if either <i>a</i> or <i>b</i> are not elements of the disjoint set.</p> <p>This method runs in amortized time O(alpha(N)), where N is the number of elements in the larger partition and alpha is the inverse Ackermann function.</p> </dd> 
<dt><i>disjointsetName</i> <b>merge</b> <i>a</i> <i>b</i></dt> 
<dd>Determines the partitions the elements <i>a</i> and <i>b</i> are contained in and merges them into a single partition. If the two elements were already contained in the same partition nothing will change. <p>The result of the method is the empty string.</p> <p>This method runs in amortized time O(alpha(N)), where N is the number of items in the larger of the partitions being merged. The worst case time is O(N).</p> </dd> 
<dt><i>disjointsetName</i> <b>find</b> <i>e</i></dt> 
<dd>Returns a list of the members of the partition of the disjoint set which contains the element <i>e</i>. <p>This method runs in O(N*alpha(N)) time, where N is the total number of items in the disjoint set and alpha is the inverse Ackermann function, See <b>find-exemplar</b> for a faster method, if all that is needed is a unique identifier for the partition, rather than an enumeration of all its elements.</p> </dd> 
<dt><i>disjointsetName</i> <b>exemplars</b></dt> 
<dd>Returns a list containing an exemplar of each partition in the disjoint set. The exemplar is a member of the partition, chosen arbitrarily. <p>This method runs in O(N*alpha(N)) time, where N is the total number of items in the disjoint set and alpha is the inverse Ackermann function.</p> </dd> 
<dt><i>disjointsetName</i> <b>find-exemplar</b> <i>e</i></dt> 
<dd>Returns the exemplar of the partition of the disjoint set containing the element <i>e</i>. Throws an error if <i>e</i> is not found in the disjoint set. The exemplar is an arbitrarily chosen member of the partition. The only operation that will change the exemplar of any partition is <b>merge</b>. <p>This method runs in O(alpha(N)) time, where N is the number of items in the partition containing E, and alpha is the inverse Ackermann function.</p> </dd> 
<dt><i>disjointsetName</i> <b>destroy</b></dt> 
<dd>Destroys the disjoint set object and all associated memory.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: disjointset</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>disjoint set, equivalence class, find, merge find, partition, partitioned set, union</p> <h2>CATEGORY</h2>
<p>Data structures</p>
