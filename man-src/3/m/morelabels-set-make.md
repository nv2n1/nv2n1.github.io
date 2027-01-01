---
title: "MoreLabels.Set.Make(3)"
name: "morelabels-set-make"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-set-make/"
description: "MoreLabels.Set.Make – Functor building an implementation of the set structure given a totally ordered type."
---

<p>MoreLabels.Set.Make – Functor building an implementation of the set structure given a totally ordered type.</p> <h2>Module</h2>
<p>Module MoreLabels.Set.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the set structure given a totally ordered type.</p>

<p><b>Parameters:</b></p>
<p>&quot;Ord&quot;</p>
<p><b>MoreLabels.Set.OrderedType</b></p>

 <h3>Sets</h3>
<p><i>type elt</i></p>

<p>The type of the set elements.</p>

<p><i>type t</i></p>

<p>The type of sets.</p>

<p><i>val empty</i> : <b>t</b></p>
<p>The empty set.</p>

<p><i>val add</i> : <b>elt -&gt; t -&gt; t</b></p>

<p><b>add x s</b> returns a set containing all elements of <b>s</b> , plus <b>x</b> . If <b>x</b> was already in <b>s</b> , <b>s</b> is returned unchanged (the result of the function is then physically equal to <b>s</b> ).</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><i>val singleton</i> : <b>elt -&gt; t</b></p>

<p><b>singleton x</b> returns the one-element set containing only <b>x</b> .</p>

<p><i>val remove</i> : <b>elt -&gt; t -&gt; t</b></p>

<p><b>remove x s</b> returns a set containing all elements of <b>s</b> , except <b>x</b> . If <b>x</b> was not in <b>s</b> , <b>s</b> is returned unchanged (the result of the function is then physically equal to <b>s</b> ).</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><i>val union</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Set union.</p>

<p><i>val inter</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Set intersection.</p>

<p><i>val disjoint</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>Test if two sets are disjoint.</p>

<p><b>Since</b> 4.08</p>

<p><i>val diff</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Set difference: <b>diff s1 s2</b> contains the elements of <b>s1</b> that are not in <b>s2</b> .</p>

<p><i>val cardinal</i> : <b>t -&gt; int</b></p>
<p>Return the number of elements of a set.</p>

 <h3>Elements</h3>
<p><i>val elements</i> : <b>t -&gt; elt list</b></p>
<p>Return the list of all elements of the given set. The returned list is sorted in increasing order with respect to the ordering <b>Ord.compare</b> , where <b>Ord</b> is the argument given to <b>MoreLabels.Set.Make</b> .</p>

<p><i>val min_elt</i> : <b>t -&gt; elt</b></p>
<p>Return the smallest element of the given set (with respect to the <b>Ord.compare</b> ordering), or raise <b>Not_found</b> if the set is empty.</p>

<p><i>val min_elt_opt</i> : <b>t -&gt; elt option</b></p>
<p>Return the smallest element of the given set (with respect to the <b>Ord.compare</b> ordering), or <b>None</b> if the set is empty.</p>

<p><b>Since</b> 4.05</p>

<p><i>val max_elt</i> : <b>t -&gt; elt</b></p>
<p>Same as <b>MoreLabels.Set.S.min_elt</b> , but returns the largest element of the given set.</p>

<p><i>val max_elt_opt</i> : <b>t -&gt; elt option</b></p>
<p>Same as <b>MoreLabels.Set.S.min_elt_opt</b> , but returns the largest element of the given set.</p>

<p><b>Since</b> 4.05</p>

<p><i>val choose</i> : <b>t -&gt; elt</b></p>
<p>Return one element of the given set, or raise <b>Not_found</b> if the set is empty. Which element is chosen is unspecified, but equal elements will be chosen for equal sets.</p>

<p><i>val choose_opt</i> : <b>t -&gt; elt option</b></p>
<p>Return one element of the given set, or <b>None</b> if the set is empty. Which element is chosen is unspecified, but equal elements will be chosen for equal sets.</p>

<p><b>Since</b> 4.05</p>

 <h3>Searching</h3>
<p><i>val find</i> : <b>elt -&gt; t -&gt; elt</b></p>

<p><b>find x s</b> returns the element of <b>s</b> equal to <b>x</b> (according to <b>Ord.compare</b> ), or raise <b>Not_found</b> if no such element exists.</p>

<p><b>Since</b> 4.01</p>

<p><i>val find_opt</i> : <b>elt -&gt; t -&gt; elt option</b></p>

<p><b>find_opt x s</b> returns the element of <b>s</b> equal to <b>x</b> (according to <b>Ord.compare</b> ), or <b>None</b> if no such element exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_first</i> : <b>f:(elt -&gt; bool) -&gt;</b> <b>t -&gt; elt</b></p>

<p><b>find_first ~f s</b> , where <b>f</b> is a monotonically increasing function, returns the lowest element <b>e</b> of <b>s</b> such that <b>f e</b> , or raises <b>Not_found</b> if no such element exists.</p>
<p>For example, <b>find_first (fun e -&gt; Ord.compare e x &gt;= 0) s</b> will return the first element <b>e</b> of <b>s</b> where <b>Ord.compare e x &gt;= 0</b> (intuitively: <b>e &gt;= x</b> ), or raise <b>Not_found</b> if <b>x</b> is greater than any element of <b>s</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_first_opt</i> : <b>f:(elt -&gt; bool) -&gt;</b> <b>t -&gt; elt option</b></p>

<p><b>find_first_opt ~f s</b> , where <b>f</b> is a monotonically increasing function, returns an option containing the lowest element <b>e</b> of <b>s</b> such that <b>f e</b> , or <b>None</b> if no such element exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_last</i> : <b>f:(elt -&gt; bool) -&gt;</b> <b>t -&gt; elt</b></p>

<p><b>find_last ~f s</b> , where <b>f</b> is a monotonically decreasing function, returns the highest element <b>e</b> of <b>s</b> such that <b>f e</b> , or raises <b>Not_found</b> if no such element exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_last_opt</i> : <b>f:(elt -&gt; bool) -&gt;</b> <b>t -&gt; elt option</b></p>

<p><b>find_last_opt ~f s</b> , where <b>f</b> is a monotonically decreasing function, returns an option containing the highest element <b>e</b> of <b>s</b> such that <b>f e</b> , or <b>None</b> if no such element exists.</p>

<p><b>Since</b> 4.05</p>

 <h3>Traversing</h3>
<p><i>val iter</i> : <b>f:(elt -&gt; unit) -&gt; t -&gt; unit</b></p>

<p><b>iter ~f s</b> applies <b>f</b> in turn to all elements of <b>s</b> . The elements of <b>s</b> are presented to <b>f</b> in increasing order with respect to the ordering over the type of the elements.</p>

<p><i>val fold</i> : <b>f:(elt -&gt; 'acc -&gt; 'acc) -&gt;</b> <b>t -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold ~f s init</b> computes <b>(f xN ... (f x2 (f x1 init))...)</b> , where <b>x1 ... xN</b> are the elements of <b>s</b> , in increasing order.</p>

 <h3>Transforming</h3>
<p><i>val map</i> : <b>f:(elt -&gt; elt) -&gt;</b> <b>t -&gt; t</b></p>

<p><b>map ~f s</b> is the set whose elements are <b>f a0</b> , <b>f a1</b> ... <b>f</b> <br/> aN , where <b>a0</b> , <b>a1</b> ... <b>aN</b> are the elements of <b>s</b> .</p>
<p>The elements are passed to <b>f</b> in increasing order with respect to the ordering over the type of the elements.</p>
<p>If no element of <b>s</b> is changed by <b>f</b> , <b>s</b> is returned unchanged. (If each output of <b>f</b> is physically equal to its input, the returned set is physically equal to <b>s</b> .)</p>

<p><b>Since</b> 4.04</p>

<p><i>val filter</i> : <b>f:(elt -&gt; bool) -&gt; t -&gt; t</b></p>

<p><b>filter ~f s</b> returns the set of all elements in <b>s</b> that satisfy predicate <b>f</b> . If <b>f</b> satisfies every element in <b>s</b> , <b>s</b> is returned unchanged (the result of the function is then physically equal to <b>s</b> ).</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><i>val filter_map</i> : <b>f:(elt -&gt; elt option) -&gt;</b> <b>t -&gt; t</b></p>

<p><b>filter_map ~f s</b> returns the set of all <b>v</b> such that <b>f x = Some v</b> for some element <b>x</b> of <b>s</b> .</p>
<p>For example,</p>
<pre><b>filter_map (fun n -&gt; if n mod 2 = 0 then Some (n / 2) else None) s</b>
</pre><p>is the set of halves of the even elements of <b>s</b> .</p><p>If no element of <b>s</b> is changed or dropped by <b>f</b> (if <b>f x = Some x</b> for each element <b>x</b> ), then <b>s</b> is returned unchanged: the result of the function is then physically equal to <b>s</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val partition</i> : <b>f:(elt -&gt; bool) -&gt;</b> <b>t -&gt; t * t</b></p>

<p><b>partition ~f s</b> returns a pair of sets <b>(s1, s2)</b> , where <b>s1</b> is the set of all the elements of <b>s</b> that satisfy the predicate <b>f</b> , and <b>s2</b> is the set of all the elements of <b>s</b> that do not satisfy <b>f</b> .</p>

<p><i>val split</i> : <b>elt -&gt;</b> <b>t -&gt; t * bool * t</b></p>

<p><b>split x s</b> returns a triple <b>(l, present, r)</b> , where <b>l</b> is the set of elements of <b>s</b> that are strictly less than <b>x</b> ; <b>r</b> is the set of elements of <b>s</b> that are strictly greater than <b>x</b> ; <b>present</b> is <b>false</b> if <b>s</b> contains no element equal to <b>x</b> , or <b>true</b> if <b>s</b> contains an element equal to <b>x</b> .</p>

 <h3>Predicates and comparisons</h3>
<p><i>val is_empty</i> : <b>t -&gt; bool</b></p>
<p>Test whether a set is empty or not.</p>

<p><i>val mem</i> : <b>elt -&gt; t -&gt; bool</b></p>

<p><b>mem x s</b> tests whether <b>x</b> belongs to the set <b>s</b> .</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>equal s1 s2</b> tests whether the sets <b>s1</b> and <b>s2</b> are equal, that is, contain equal elements.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>Total ordering between sets. Can be used as the ordering function for doing sets of sets.</p>

<p><i>val subset</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>subset s1 s2</b> tests whether the set <b>s1</b> is a subset of the set <b>s2</b> .</p>

<p><i>val for_all</i> : <b>f:(elt -&gt; bool) -&gt; t -&gt; bool</b></p>

<p><b>for_all ~f s</b> checks if all elements of the set satisfy the predicate <b>f</b> .</p>

<p><i>val exists</i> : <b>f:(elt -&gt; bool) -&gt; t -&gt; bool</b></p>

<p><b>exists ~f s</b> checks if at least one element of the set satisfies the predicate <b>f</b> .</p>

 <h3>Converting</h3>
<p><i>val to_list</i> : <b>t -&gt; elt list</b></p>

<p><b>to_list s</b> is <b>MoreLabels.Set.S.elements</b> <b>s</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val of_list</i> : <b>elt list -&gt; t</b></p>

<p><b>of_list l</b> creates a set from a list of elements. This is usually more efficient than folding <b>add</b> over the list, except perhaps for lists with many duplicated elements.</p>

<p><b>Since</b> 4.02</p>

<p><i>val to_seq_from</i> : <b>elt -&gt;</b> <b>t -&gt; elt Seq.t</b></p>

<p><b>to_seq_from x s</b> iterates on a subset of the elements of <b>s</b> in ascending order, from <b>x</b> or above.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seq</i> : <b>t -&gt; elt Seq.t</b></p>
<p>Iterate on the whole set, in ascending order</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_rev_seq</i> : <b>t -&gt; elt Seq.t</b></p>
<p>Iterate on the whole set, in descending order</p>

<p><b>Since</b> 4.12</p>

<p><i>val add_seq</i> : <b>elt Seq.t -&gt; t -&gt; t</b></p>
<p>Add the given elements to the set, in order.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>elt Seq.t -&gt; t</b></p>
<p>Build a set from the given bindings</p>

<p><b>Since</b> 4.07</p>
