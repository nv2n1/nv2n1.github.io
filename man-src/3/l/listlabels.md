---
title: "ListLabels(3)"
name: "listlabels"
section: "3"
letter: "l"
url: "/docs/linux/man/3-listlabels/"
description: "ListLabels – List operations."
---

<p>ListLabels – List operations.</p> <h2>Module</h2>
<p>Module ListLabels</p> <h2>Documentation</h2>
<p>Module <b>ListLabels</b> <br/> : <b>sig end</b></p>

<p>List operations.</p>
<p>Some functions are flagged as not tail-recursive. A tail-recursive function uses constant stack space, while a non-tail-recursive function uses stack space proportional to the length of its list argument, which can be a problem with very long lists. When the function takes several list arguments, an approximate formula giving stack usage (in some unspecified constant unit) is shown in parentheses.</p>
<p>The above considerations can usually be ignored if your lists are not longer than about 10000 elements.</p>
<p>The labeled version of this module can be used as described in the <b>StdLabels</b> module.</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a list</b> = <br/> | [] <br/> | (::) <b>of</b> <b>'a * 'a list</b></p>

<p>An alias for the type of lists.</p>

<p><i>val length</i> : <b>'a list -&gt; int</b></p>
<p>Return the length (number of elements) of the given list.</p>

<p><i>val compare_lengths</i> : <b>'a list -&gt; 'b list -&gt; int</b></p>
<p>Compare the lengths of two lists. <b>compare_lengths l1 l2</b> is equivalent to <b>compare (length l1) (length l2)</b> , except that the computation stops after reaching the end of the shortest list.</p>

<p><b>Since</b> 4.05</p>

<p><i>val compare_length_with</i> : <b>'a list -&gt; len:int -&gt; int</b></p>
<p>Compare the length of a list to an integer. <b>compare_length_with l len</b> is equivalent to <b>compare (length l) len</b> , except that the computation stops after at most <b>len</b> iterations on the list.</p>

<p><b>Since</b> 4.05</p>

<p><i>val is_empty</i> : <b>'a list -&gt; bool</b></p>

<p><b>is_empty l</b> is true if and only if <b>l</b> has no elements. It is equivalent to <b>compare_length_with l 0 = 0</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val cons</i> : <b>'a -&gt; 'a list -&gt; 'a list</b></p>

<p><b>cons x xs</b> is <b>x :: xs</b></p>

<p><b>Since</b> 4.05</p>

<p><i>val singleton</i> : <b>'a -&gt; 'a list</b></p>

<p><b>singleton x</b> returns the one-element list <b>[x]</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val hd</i> : <b>'a list -&gt; 'a</b></p>
<p>Return the first element of the given list.</p>

<p><b>Raises Failure</b> if the list is empty.</p>

<p><i>val tl</i> : <b>'a list -&gt; 'a list</b></p>
<p>Return the given list without its first element.</p>

<p><b>Raises Failure</b> if the list is empty.</p>

<p><i>val nth</i> : <b>'a list -&gt; int -&gt; 'a</b></p>
<p>Return the <b>n</b> -th element of the given list. The first element (head of the list) is at position 0.</p>

<p><b>Raises Failure</b> if the list is too short.</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val nth_opt</i> : <b>'a list -&gt; int -&gt; 'a option</b></p>
<p>Return the <b>n</b> -th element of the given list. The first element (head of the list) is at position 0. Return <b>None</b> if the list is too short.</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val rev</i> : <b>'a list -&gt; 'a list</b></p>
<p>List reversal.</p>

<p><i>val init</i> : <b>len:int -&gt; f:(int -&gt; 'a) -&gt; 'a list</b></p>

<p><b>init ~len ~f</b> is <b>[f 0; f 1; ...; f (len-1)]</b> , evaluated left to right.</p>

<p><b>Since</b> 4.06</p>

<p><b>Raises Invalid_argument</b> if <b>len &lt; 0</b> .</p>

<p><i>val append</i> : <b>'a list -&gt; 'a list -&gt; 'a list</b></p>

<p><b>append l0 l1</b> appends <b>l1</b> to <b>l0</b> . Same function as the infix operator <b>@</b> .</p>

<p><b>Since</b> 5.1 this function is tail-recursive.</p>

<p><i>val rev_append</i> : <b>'a list -&gt; 'a list -&gt; 'a list</b></p>

<p><b>rev_append l1 l2</b> reverses <b>l1</b> and concatenates it with <b>l2</b> . This is equivalent to <b>(</b> <b>ListLabels.rev</b> <b>l1) @ l2</b> .</p>

<p><i>val concat</i> : <b>'a list list -&gt; 'a list</b></p>
<p>Concatenate a list of lists. The elements of the argument are all concatenated together (in the same order) to give the result. Not tail-recursive (length of the argument + length of the longest sub-list).</p>

<p><i>val flatten</i> : <b>'a list list -&gt; 'a list</b></p>
<p>Same as <b>ListLabels.concat</b> . Not tail-recursive (length of the argument + length of the longest sub-list).</p>

 <h3>Comparison</h3>
<p><i>val equal</i> : <b>eq:('a -&gt; 'a -&gt; bool) -&gt; 'a list -&gt; 'a list -&gt; bool</b></p>

<p><b>equal eq [a1; ...; an] [b1; ..; bm]</b> holds when the two input lists have the same length, and for each pair of elements <b>ai</b> , <b>bi</b> at the same position we have <b>eq ai bi</b> .</p>
<p>Note: the <b>eq</b> function may be called even if the lists have different length. If you know your equality function is costly, you may want to check <b>ListLabels.compare_lengths</b> first.</p>

<p><b>Since</b> 4.12</p>

<p><i>val compare</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list -&gt; int</b></p>

<p><b>compare cmp [a1; ...; an] [b1; ...; bm]</b> performs a lexicographic comparison of the two input lists, using the same <b>'a -&gt; 'a -&gt; int</b> interface as <b>compare</b> :</p>

<p>- <b>a1 :: l1</b> is smaller than <b>a2 :: l2</b> (negative result) if <b>a1</b> is smaller than <b>a2</b> , or if they are equal (0 result) and <b>l1</b> is smaller than <b>l2</b></p>

<p>-the empty list <b>[]</b> is strictly smaller than non-empty lists</p>
<p>Note: the <b>cmp</b> function will be called even if the lists have different lengths.</p>

<p><b>Since</b> 4.12</p>

 <h3>Iterators</h3>
<p><i>val iter</i> : <b>f:('a -&gt; unit) -&gt; 'a list -&gt; unit</b></p>

<p><b>iter ~f [a1; ...; an]</b> applies function <b>f</b> in turn to <b>[a1; ...; an]</b> . It is equivalent to <b>f a1; f a2; ...; f an</b> .</p>

<p><i>val iteri</i> : <b>f:(int -&gt; 'a -&gt; unit) -&gt; 'a list -&gt; unit</b></p>
<p>Same as <b>ListLabels.iter</b> , but the function is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 4.00</p>

<p><i>val map</i> : <b>f:('a -&gt; 'b) -&gt; 'a list -&gt; 'b list</b></p>

<p><b>map ~f [a1; ...; an]</b> applies function <b>f</b> to <b>a1, ..., an</b> , and builds the list <b>[f a1; ...; f an]</b> with the results returned by <b>f</b> .</p>

<p><i>val mapi</i> : <b>f:(int -&gt; 'a -&gt; 'b) -&gt; 'a list -&gt; 'b list</b></p>
<p>Same as <b>ListLabels.map</b> , but the function is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 4.00</p>

<p><i>val rev_map</i> : <b>f:('a -&gt; 'b) -&gt; 'a list -&gt; 'b list</b></p>

<p><b>rev_map ~f l</b> gives the same result as <b>ListLabels.rev</b> <b>(</b> <b>ListLabels.map</b> <b>f l)</b> , but is more efficient.</p>

<p><i>val filter_map</i> : <b>f:('a -&gt; 'b option) -&gt; 'a list -&gt; 'b list</b></p>

<p><b>filter_map ~f l</b> applies <b>f</b> to every element of <b>l</b> , filters out the <b>None</b> elements and returns the list of the arguments of the <b>Some</b> elements.</p>

<p><b>Since</b> 4.08</p>

<p><i>val concat_map</i> : <b>f:('a -&gt; 'b list) -&gt; 'a list -&gt; 'b list</b></p>

<p><b>concat_map ~f l</b> gives the same result as <b>ListLabels.concat</b> <b>(</b> <b>ListLabels.map</b> <b>f l)</b> . Tail-recursive.</p>

<p><b>Since</b> 4.10</p>

<p><i>val fold_left_map</i> : <b>f:('acc -&gt; 'a -&gt; 'acc * 'b) -&gt; init:'acc -&gt; 'a list -&gt; 'acc * 'b list</b></p>

<p><b>fold_left_map</b> is a combination of <b>fold_left</b> and <b>map</b> that threads an accumulator through calls to <b>f</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val fold_left</i> : <b>f:('acc -&gt; 'a -&gt; 'acc) -&gt; init:'acc -&gt; 'a list -&gt; 'acc</b></p>

<p><b>fold_left ~f ~init [b1; ...; bn]</b> is <b>f (... (f (f init b1) b2) ...) bn</b> .</p>

<p><i>val fold_right</i> : <b>f:('a -&gt; 'acc -&gt; 'acc) -&gt; 'a list -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right ~f [a1; ...; an] ~init</b> is <b>f a1 (f a2 (... (f an init) ...))</b> . Not tail-recursive.</p>

 <h3>Iterators on two lists</h3>
<p><i>val iter2</i> : <b>f:('a -&gt; 'b -&gt; unit) -&gt; 'a list -&gt; 'b list -&gt; unit</b></p>

<p><b>iter2 ~f [a1; ...; an] [b1; ...; bn]</b> calls in turn <b>f a1 b1; ...; f an bn</b> .</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths.</p>

<p><i>val map2</i> : <b>f:('a -&gt; 'b -&gt; 'c) -&gt; 'a list -&gt; 'b list -&gt; 'c list</b></p>

<p><b>map2 ~f [a1; ...; an] [b1; ...; bn]</b> is <b>[f a1 b1; ...; f an bn]</b> .</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths.</p>

<p><i>val rev_map2</i> : <b>f:('a -&gt; 'b -&gt; 'c) -&gt; 'a list -&gt; 'b list -&gt; 'c list</b></p>

<p><b>rev_map2 ~f l1 l2</b> gives the same result as <b>ListLabels.rev</b> <b>(</b> <b>ListLabels.map2</b> <b>f l1 l2)</b> , but is more efficient.</p>

<p><i>val fold_left2</i> : <b>f:('acc -&gt; 'a -&gt; 'b -&gt; 'acc) -&gt; init:'acc -&gt; 'a list -&gt; 'b list -&gt; 'acc</b></p>

<p><b>fold_left2 ~f ~init [a1; ...; an] [b1; ...; bn]</b> is <b>f (... (f (f init a1 b1) a2 b2) ...) an bn</b> .</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths.</p>

<p><i>val fold_right2</i> : <b>f:('a -&gt; 'b -&gt; 'acc -&gt; 'acc) -&gt; 'a list -&gt; 'b list -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right2 ~f [a1; ...; an] [b1; ...; bn] ~init</b> is <b>f a1 b1 (f a2 b2 (... (f an bn init) ...))</b> .</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths. Not tail-recursive.</p>

 <h3>List scanning</h3>
<p><i>val for_all</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; bool</b></p>

<p><b>for_all ~f [a1; ...; an]</b> checks if all elements of the list satisfy the predicate <b>f</b> . That is, it returns <b>(f a1) &amp;&amp; (f a2) &amp;&amp; ... &amp;&amp; (f an)</b> for a non-empty list and <b>true</b> if the list is empty.</p>

<p><i>val exists</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; bool</b></p>

<p><b>exists ~f [a1; ...; an]</b> checks if at least one element of the list satisfies the predicate <b>f</b> . That is, it returns <b>(f a1) || (f a2) || ... || (f an)</b> for a non-empty list and <b>false</b> if the list is empty.</p>

<p><i>val for_all2</i> : <b>f:('a -&gt; 'b -&gt; bool) -&gt; 'a list -&gt; 'b list -&gt; bool</b></p>
<p>Same as <b>ListLabels.for_all</b> , but for a two-argument predicate.</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths.</p>

<p><i>val exists2</i> : <b>f:('a -&gt; 'b -&gt; bool) -&gt; 'a list -&gt; 'b list -&gt; bool</b></p>
<p>Same as <b>ListLabels.exists</b> , but for a two-argument predicate.</p>

<p><b>Raises Invalid_argument</b> if the two lists are determined to have different lengths.</p>

<p><i>val mem</i> : <b>'a -&gt; set:'a list -&gt; bool</b></p>

<p><b>mem a ~set</b> is true if and only if <b>a</b> is equal to an element of <b>set</b> .</p>

<p><i>val memq</i> : <b>'a -&gt; set:'a list -&gt; bool</b></p>
<p>Same as <b>ListLabels.mem</b> , but uses physical equality instead of structural equality to compare list elements.</p>

 <h3>List searching</h3>
<p><i>val find</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a</b></p>

<p><b>find ~f l</b> returns the first element of the list <b>l</b> that satisfies the predicate <b>f</b> .</p>

<p><b>Raises Not_found</b> if there is no value that satisfies <b>f</b> in the list <b>l</b> .</p>

<p><i>val find_opt</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a option</b></p>

<p><b>find ~f l</b> returns the first element of the list <b>l</b> that satisfies the predicate <b>f</b> . Returns <b>None</b> if there is no value that satisfies <b>f</b> in the list <b>l</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_index</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; int option</b></p>

<p><b>find_index ~f xs</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the list <b>xs</b> that satisfies <b>f x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>

<p><b>Since</b> 5.1</p>

<p><i>val find_map</i> : <b>f:('a -&gt; 'b option) -&gt; 'a list -&gt; 'b option</b></p>

<p><b>find_map ~f l</b> applies <b>f</b> to the elements of <b>l</b> in order, and returns the first result of the form <b>Some v</b> , or <b>None</b> if none exist.</p>

<p><b>Since</b> 4.10</p>

<p><i>val find_mapi</i> : <b>f:(int -&gt; 'a -&gt; 'b option) -&gt; 'a list -&gt; 'b option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 5.1</p>

<p><i>val filter</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a list</b></p>

<p><b>filter ~f l</b> returns all the elements of the list <b>l</b> that satisfy the predicate <b>f</b> . The order of the elements in the input list is preserved.</p>

<p><i>val find_all</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a list</b></p>

<p><b>find_all</b> is another name for <b>ListLabels.filter</b> .</p>

<p><i>val filteri</i> : <b>f:(int -&gt; 'a -&gt; bool) -&gt; 'a list -&gt; 'a list</b></p>
<p>Same as <b>ListLabels.filter</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 4.11</p>

 <h3>List manipulation</h3>
<p><i>val take</i> : <b>int -&gt; 'a list -&gt; 'a list</b></p>

<p><b>take n l</b> returns the prefix of <b>l</b> of length <b>n</b> , or a copy of <b>l</b> if <b>n &gt; length l</b> . This is the empty list if <b>n</b> is negative.</p>
<p>Warning. In version 5.3 only, this function raises <b>Invalid_argument</b> for negative <b>n</b> values.</p>

<p><b>Since</b> 5.3</p>

<p><i>val drop</i> : <b>int -&gt; 'a list -&gt; 'a list</b></p>

<p><b>drop n l</b> returns the suffix of <b>l</b> after <b>n</b> elements, or <b>[]</b> if <b>n &gt; length l</b> . This is <b>l</b> if <b>n</b> is negative.</p>
<p>Warning. In version 5.3 only, this function raises <b>Invalid_argument</b> for negative <b>n</b> values.</p>

<p><b>Since</b> 5.3</p>

<p><i>val take_while</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a list</b></p>

<p><b>take_while p l</b> is the longest (possibly empty) prefix of <b>l</b> containing only elements that satisfy <b>p</b> .</p>

<p><b>Since</b> 5.3</p>

<p><i>val drop_while</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a list</b></p>

<p><b>drop_while p l</b> is the longest (possibly empty) suffix of <b>l</b> starting at the first element that does not satisfy <b>p</b> .</p>

<p><b>Since</b> 5.3</p>

<p><i>val partition</i> : <b>f:('a -&gt; bool) -&gt; 'a list -&gt; 'a list * 'a list</b></p>

<p><b>partition ~f l</b> returns a pair of lists <b>(l1, l2)</b> , where <b>l1</b> is the list of all the elements of <b>l</b> that satisfy the predicate <b>f</b> , and <b>l2</b> is the list of all the elements of <b>l</b> that do not satisfy <b>f</b> . The order of the elements in the input list is preserved.</p>

<p><i>val partition_map</i> : <b>f:('a -&gt; ('b, 'c) Either.t) -&gt; 'a list -&gt; 'b list * 'c list</b></p>

<p><b>partition_map f l</b> returns a pair of lists <b>(l1, l2)</b> such that, for each element <b>x</b> of the input list <b>l</b> :</p>
<p>-if <b>f x</b> is <b>Left y1</b> , then <b>y1</b> is in <b>l1</b> , and</p>
<p>-if <b>f x</b> is <b>Right y2</b> , then <b>y2</b> is in <b>l2</b> .</p>
<p>The output elements are included in <b>l1</b> and <b>l2</b> in the same relative order as the corresponding input elements in <b>l</b> .</p>
<p>In particular, <b>partition_map (fun x -&gt; if f x then Left x else Right x) l</b> is equivalent to <b>partition f l</b> .</p>

<p><b>Since</b> 4.12</p>

 <h3>Association lists</h3>
<p><i>val assoc</i> : <b>'a -&gt; ('a * 'b) list -&gt; 'b</b></p>

<p><b>assoc a l</b> returns the value associated with key <b>a</b> in the list of pairs <b>l</b> . That is, <b>assoc a [ ...; (a,b); ...] = b</b> if <b>(a,b)</b> is the leftmost binding of <b>a</b> in list <b>l</b> .</p>

<p><b>Raises Not_found</b> if there is no value associated with <b>a</b> in the list <b>l</b> .</p>

<p><i>val assoc_opt</i> : <b>'a -&gt; ('a * 'b) list -&gt; 'b option</b></p>

<p><b>assoc_opt a l</b> returns the value associated with key <b>a</b> in the list of pairs <b>l</b> . That is, <b>assoc_opt a [ ...; (a,b); ...] = Some b</b> if <b>(a,b)</b> is the leftmost binding of <b>a</b> in list <b>l</b> . Returns <b>None</b> if there is no value associated with <b>a</b> in the list <b>l</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val assq</i> : <b>'a -&gt; ('a * 'b) list -&gt; 'b</b></p>
<p>Same as <b>ListLabels.assoc</b> , but uses physical equality instead of structural equality to compare keys.</p>

<p><i>val assq_opt</i> : <b>'a -&gt; ('a * 'b) list -&gt; 'b option</b></p>
<p>Same as <b>ListLabels.assoc_opt</b> , but uses physical equality instead of structural equality to compare keys.</p>

<p><b>Since</b> 4.05</p>

<p><i>val mem_assoc</i> : <b>'a -&gt; map:('a * 'b) list -&gt; bool</b></p>
<p>Same as <b>ListLabels.assoc</b> , but simply return <b>true</b> if a binding exists, and <b>false</b> if no bindings exist for the given key.</p>

<p><i>val mem_assq</i> : <b>'a -&gt; map:('a * 'b) list -&gt; bool</b></p>
<p>Same as <b>ListLabels.mem_assoc</b> , but uses physical equality instead of structural equality to compare keys.</p>

<p><i>val remove_assoc</i> : <b>'a -&gt; ('a * 'b) list -&gt; ('a * 'b) list</b></p>

<p><b>remove_assoc a l</b> returns the list of pairs <b>l</b> without the first pair with key <b>a</b> , if any. Not tail-recursive.</p>

<p><i>val remove_assq</i> : <b>'a -&gt; ('a * 'b) list -&gt; ('a * 'b) list</b></p>
<p>Same as <b>ListLabels.remove_assoc</b> , but uses physical equality instead of structural equality to compare keys. Not tail-recursive.</p>

 <h3>Lists of pairs</h3>
<p><i>val split</i> : <b>('a * 'b) list -&gt; 'a list * 'b list</b></p>
<p>Transform a list of pairs into a pair of lists: <b>split [(a1,b1); ...; (an,bn)]</b> is <b>([a1; ...; an], [b1; ...; bn])</b> . Not tail-recursive.</p>

<p><i>val combine</i> : <b>'a list -&gt; 'b list -&gt; ('a * 'b) list</b></p>
<p>Transform a pair of lists into a list of pairs: <b>combine [a1; ...; an] [b1; ...; bn]</b> is <b>[(a1,b1); ...; (an,bn)]</b> .</p>

<p><b>Raises Invalid_argument</b> if the two lists have different lengths. Not tail-recursive.</p>

 <h3>Sorting</h3>
<p><i>val sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>
<p>Sort a list in increasing order according to a comparison function. The comparison function must return 0 if its arguments compare as equal, a positive integer if the first is greater, and a negative integer if the first is smaller (see Array.sort for a complete specification). For example, <b>compare</b> is a suitable comparison function. The resulting list is sorted in increasing order. <b>ListLabels.sort</b> is guaranteed to run in constant heap space (in addition to the size of the result list) and logarithmic stack space.</p>
<p>The current implementation uses Merge Sort. It runs in constant heap space and logarithmic stack space.</p>

<p><i>val stable_sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>
<p>Same as <b>ListLabels.sort</b> , but the sorting algorithm is guaranteed to be stable (i.e. elements that compare equal are kept in their original order).</p>
<p>The current implementation uses Merge Sort. It runs in constant heap space and logarithmic stack space.</p>

<p><i>val fast_sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>
<p>Same as <b>ListLabels.sort</b> or <b>ListLabels.stable_sort</b> , whichever is faster on typical input.</p>

<p><i>val sort_uniq</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list</b></p>
<p>Same as <b>ListLabels.sort</b> , but also remove duplicates: if multiple elements compare equal, keep only the first.</p>

<p><b>Before5.4</b> the element kept was not necessarily the first one.</p>

<p><b>Since</b> 4.03</p>

<p><i>val merge</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a list -&gt; 'a list -&gt; 'a list</b></p>
<p>Merge two lists: Assuming that <b>l1</b> and <b>l2</b> are sorted according to the comparison function <b>cmp</b> , <b>merge ~cmp l1 l2</b> will return a sorted list containing all the elements of <b>l1</b> and <b>l2</b> . If several elements compare equal, the elements of <b>l1</b> will be before the elements of <b>l2</b> . Not tail-recursive (sum of the lengths of the arguments).</p>

 <h3>Lists and Sequences</h3>
<p><i>val to_seq</i> : <b>'a list -&gt; 'a Seq.t</b></p>
<p>Iterate on the list.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a list</b></p>
<p>Create a list from a sequence.</p>

<p><b>Since</b> 4.07</p>
