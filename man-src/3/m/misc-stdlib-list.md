---
title: "Misc.Stdlib.List(3)"
name: "misc-stdlib-list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-stdlib-list/"
description: "Misc.Stdlib.List – Extensions to the List module"
---

<p>Misc.Stdlib.List – Extensions to the List module</p> <h2>Module</h2>
<p>Module Misc.Stdlib.List</p> <h2>Documentation</h2>
<p>Module <b>List</b> <br/> : <b>sig end</b></p>

 <h3>Extensions to the List module</h3>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a list</b></p>

<p><i>val compare</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a t -&gt; 'a t -&gt; int</b></p>
<p>The lexicographic order supported by the provided order. There is no constraint on the relative lengths of the lists.</p>

<p><i>val equal</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; 'a t -&gt; bool</b></p>
<p>Returns <b>true</b> if and only if the given lists have the same length and content with respect to the given equality function.</p>

<p><i>val some_if_all_elements_are_some</i> : <b>'a option t -&gt; 'a t option</b></p>
<p>If all elements of the given list are <b>Some _</b> then <b>Some xs</b> is returned with the <b>xs</b> being the contents of those <b>Some</b> s, with order preserved. Otherwise return <b>None</b> .</p>

<p><i>val map2_prefix</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt;</b> <b>'a t -&gt;</b> <b>'b t -&gt; 'c t * 'b t</b></p>

<p><b>let r1, r2 = map2_prefix f l1 l2</b> If <b>l1</b> is of length n and <b>l2 = h2 @ t2</b> with h2 of length n, r1 is <b>List.map2 f l1 h1</b> and r2 is t2.</p>

<p><i>val iteri2</i> : <b>(int -&gt; 'a -&gt; 'b -&gt; unit) -&gt; 'a list -&gt; 'b list -&gt; unit</b></p>
<p>Same as <b>List.iter2</b> , but the function is applied to the index of the element as first argument (counting from 0)</p>

<p><i>val split_at</i> : <b>int -&gt; 'a t -&gt; 'a t * 'a t</b></p>

<p><b>split_at n l</b> returns the pair <b>before, after</b> where <b>before</b> is the <b>n</b> first elements of <b>l</b> and <b>after</b> the remaining ones. If <b>l</b> has less than <b>n</b> elements, raises Invalid_argument.</p>

<p><i>val chunks_of</i> : <b>int -&gt; 'a t -&gt; 'a t t</b></p>

<p><b>chunks_of n t</b> returns a list of nonempty lists whose concatenation is equal to the original list. Every list has <b>n</b> elements, except for possibly the last list, which may have fewer. <b>chunks_of</b> raises if <b>n &lt;= 0</b> .</p>

<p><i>val is_prefix</i> : <b>equal:('a -&gt; 'a -&gt; bool) -&gt; 'a list -&gt; of_:'a list -&gt; bool</b></p>
<p>Returns <b>true</b> if and only if the given list, with respect to the given equality function on list members, is a prefix of the list <b>of_</b> .</p>

<p><i>type</i> <b>'a</b> <i>longest_common_prefix_result</i> = private { <br/> longest_common_prefix : <b>'a list</b> ; <br/> first_without_longest_common_prefix : <b>'a list</b> ; <br/> second_without_longest_common_prefix : <b>'a list</b> ; <br/> }</p>

<p><i>val find_and_chop_longest_common_prefix</i> : <b>equal:('a -&gt; 'a -&gt; bool) -&gt;</b> <b>first:'a list -&gt;</b> <b>second:'a list -&gt; 'a longest_common_prefix_result</b></p>
<p>Returns the longest list that, with respect to the provided equality function, is a prefix of both of the given lists. The input lists, each with such longest common prefix removed, are also returned.</p>
