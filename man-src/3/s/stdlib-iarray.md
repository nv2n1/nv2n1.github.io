---
title: "Stdlib.Iarray(3)"
name: "stdlib-iarray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-iarray/"
description: "Stdlib.Iarray – no description"
---

<p>Stdlib.Iarray – no description</p> <h2>Module</h2>
<p>Module Stdlib.Iarray</p> <h2>Documentation</h2>
<p>Module <b>Iarray</b> <br/> : <b>(module Stdlib__Iarray)</b></p>

<p>Operations on immutable arrays. This module mirrors the API of <b>Array</b> , but omits functions that assume mutability; in addition to obviously mutating functions, it omits <b>copy</b> along with the functions <b>make</b> , <b>create_float</b> , and <b>make_matrix</b> that produce all-constant arrays. The exception is the sorting functions, which are given a copying API to replace the in-place one.</p>
<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a iarray</b></p>

<p>An alias for the type of immutable arrays.</p>

<p><i>val length</i> : <b>'a iarray -&gt; int</b></p>
<p>Return the length (number of elements) of the given immutable array.</p>

<p><i>val get</i> : <b>'a iarray -&gt; int -&gt; 'a</b></p>

<p><b>get a n</b> returns the element number <b>n</b> of immutable array <b>a</b> . The first element has number 0. The last element has number <b>length a - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is outside the range 0 to <b>(length a - 1)</b> .</p>

<p><i>val init</i> : <b>int -&gt; (int -&gt; 'a) -&gt; 'a iarray</b></p>

<p><b>init n f</b> returns a fresh immutable array of length <b>n</b> , with element number <b>i</b> initialized to the result of <b>f i</b> . In other terms, <b>init n f</b> tabulates the results of <b>f</b> applied to the integers <b>0</b> to <b>n-1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_array_length</b> . If the return type of <b>f</b> is <b>float</b> , then the maximum size is only <b>Sys.max_array_length / 2</b> .</p>

<p><i>val append</i> : <b>'a iarray -&gt; 'a iarray -&gt; 'a iarray</b></p>

<p><b>append v1 v2</b> returns a fresh immutable array containing the concatenation of the immutable arrays <b>v1</b> and <b>v2</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>length v1 + length v2 &gt; Sys.max_array_length</b> .</p>

<p><i>val concat</i> : <b>'a iarray list -&gt; 'a iarray</b></p>
<p>Same as <b>Iarray.append</b> , but concatenates a list of immutable arrays.</p>

<p><i>val sub</i> : <b>'a iarray -&gt; pos:int -&gt; len:int -&gt; 'a iarray</b></p>

<p><b>sub a ~pos ~len</b> returns a fresh immutable array of length <b>len</b> , containing the elements number <b>pos</b> to <b>pos + len - 1</b> of immutable array <b>a</b> . This creates a copy of the selected portion of the immutable array.</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid subarray of <b>a</b> ; that is, if <b>pos &lt; 0</b> , or <b>len &lt; 0</b> , or <b>pos + len &gt; length a</b> .</p>

<p><i>val to_list</i> : <b>'a iarray -&gt; 'a list</b></p>

<p><b>to_list a</b> returns the list of all the elements of <b>a</b> .</p>

<p><i>val of_list</i> : <b>'a list -&gt; 'a iarray</b></p>

<p><b>of_list l</b> returns a fresh immutable array containing the elements of <b>l</b> .</p>

<p><b>Raises Invalid_argument</b> if the length of <b>l</b> is greater than <b>Sys.max_array_length</b> .</p>

 <h3>Converting to and from mutable arrays</h3>
<p><i>val to_array</i> : <b>'a iarray -&gt; 'a array</b></p>

<p><b>to_array a</b> returns a mutable copy of the immutable array <b>a</b> ; that is, a fresh (mutable) array containing the same elements as <b>a</b></p>

<p><i>val of_array</i> : <b>'a array -&gt; 'a iarray</b></p>

<p><b>of_array ma</b> returns an immutable copy of the mutable array <b>ma</b> ; that is, a fresh immutable array containing the same elements as <b>ma</b></p>

 <h3>Comparison</h3>
<p><i>val equal</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; 'a iarray -&gt; 'a iarray -&gt; bool</b></p>

<p><b>eq [|a1; ...; an|] [|b1; ..; bm|]</b> holds when the two input immutable arrays have the same length, and for each pair of elements <b>ai, bi</b> at the same position we have <b>eq ai bi</b> .</p>

<p><i>val compare</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a iarray -&gt; 'a iarray -&gt; int</b></p>
<p>Provided the function <b>cmp</b> defines a preorder on elements, <b>compare cmp a b</b> compares first <b>a</b> and <b>b</b> by their length, and then, if equal, by their elements according to the lexicographic preorder.</p>
<p>For more details on comparison functions, see <b>Iarray.sort</b> .</p>

 <h3>Iterators</h3>
<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a iarray -&gt; unit</b></p>

<p><b>iter f a</b> applies function <b>f</b> in turn to all the elements of <b>a</b> . It is equivalent to <b>f (get a 0); f (get a 1); ...; f (get a (length a - 1)); ()</b> .</p>

<p><i>val iteri</i> : <b>(int -&gt; 'a -&gt; unit) -&gt; 'a iarray -&gt; unit</b></p>
<p>Same as <b>Iarray.iter</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; 'a iarray -&gt; 'b iarray</b></p>

<p><b>map f a</b> applies function <b>f</b> to all the elements of <b>a</b> , and builds an immutable array with the results returned by <b>f</b> : <b>[| f (get a 0); f (get a 1); ...; f (get a (length a - 1)) |]</b> .</p>

<p><i>val mapi</i> : <b>(int -&gt; 'a -&gt; 'b) -&gt; 'a iarray -&gt; 'b iarray</b></p>
<p>Same as <b>Iarray.map</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val fold_left</i> : <b>('a -&gt; 'b -&gt; 'a) -&gt; 'a -&gt; 'b iarray -&gt; 'a</b></p>

<p><b>fold_left f init a</b> computes <b>f (... (f (f init (get a 0)) (get a 1)) ...) (get a n-1)</b> , where <b>n</b> is the length of the immutable array <b>a</b> .</p>

<p><i>val fold_left_map</i> : <b>('a -&gt; 'b -&gt; 'a * 'c) -&gt; 'a -&gt; 'b iarray -&gt; 'a * 'c iarray</b></p>

<p><b>fold_left_map</b> is a combination of <b>Iarray.fold_left</b> and <b>Iarray.map</b> that threads an accumulator through calls to <b>f</b> .</p>

<p><i>val fold_right</i> : <b>('b -&gt; 'a -&gt; 'a) -&gt; 'b iarray -&gt; 'a -&gt; 'a</b></p>

<p><b>fold_right f a init</b> computes <b>f (get a 0) (f (get a 1) ( ... (f (get a (n-1)) init) ...))</b> , where <b>n</b> is the length of the immutable array <b>a</b> .</p>

 <h3>Iterators on two arrays</h3>
<p><i>val iter2</i> : <b>('a -&gt; 'b -&gt; unit) -&gt; 'a iarray -&gt; 'b iarray -&gt; unit</b></p>

<p><b>iter2 f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> .</p>

<p><b>Raises Invalid_argument</b> if the immutable arrays are not the same size.</p>

<p><i>val map2</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt; 'a iarray -&gt; 'b iarray -&gt; 'c iarray</b></p>

<p><b>map2 f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> , and builds an immutable array with the results returned by <b>f</b> : <b>[| f (get a 0) (get b 0);</b> <br/> ...; <br/> f (get a (length a - 1)) (get b (length b - 1))|] .</p>

<p><b>Raises Invalid_argument</b> if the immutable arrays are not the same size.</p>

 <h3>Array scanning</h3>
<p><i>val for_all</i> : <b>('a -&gt; bool) -&gt; 'a iarray -&gt; bool</b></p>

<p><b>for_all f [|a1; ...; an|]</b> checks if all elements of the immutable array satisfy the predicate <b>f</b> . That is, it returns <b>(f a1) &amp;&amp; (f a2) &amp;&amp; ... &amp;&amp; (f an)</b> .</p>

<p><i>val exists</i> : <b>('a -&gt; bool) -&gt; 'a iarray -&gt; bool</b></p>

<p><b>exists f [|a1; ...; an|]</b> checks if at least one element of the immutable array satisfies the predicate <b>f</b> . That is, it returns <b>(f a1) || (f a2) || ... || (f an)</b> .</p>

<p><i>val for_all2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a iarray -&gt; 'b iarray -&gt; bool</b></p>
<p>Same as <b>Iarray.for_all</b> , but for a two-argument predicate.</p>

<p><b>Raises Invalid_argument</b> if the two immutable arrays have different lengths.</p>

<p><i>val exists2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a iarray -&gt; 'b iarray -&gt; bool</b></p>
<p>Same as <b>Iarray.exists</b> , but for a two-argument predicate.</p>

<p><b>Raises Invalid_argument</b> if the two immutable arrays have different lengths.</p>

<p><i>val mem</i> : <b>'a -&gt; 'a iarray -&gt; bool</b></p>

<p><b>mem a set</b> is true if and only if <b>a</b> is structurally equal to an element of <b>l</b> (i.e. there is an <b>x</b> in <b>l</b> such that <b>compare a x = 0</b> ).</p>

<p><i>val memq</i> : <b>'a -&gt; 'a iarray -&gt; bool</b></p>
<p>Same as <b>Iarray.mem</b> , but uses physical equality instead of structural equality to compare array elements.</p>

<p><i>val find_opt</i> : <b>('a -&gt; bool) -&gt; 'a iarray -&gt; 'a option</b></p>

<p><b>find_opt f a</b> returns the first element of the immutable array <b>a</b> that satisfies the predicate <b>f</b> , or <b>None</b> if there is no value that satisfies <b>f</b> in the array <b>a</b> .</p>

<p><i>val find_index</i> : <b>('a -&gt; bool) -&gt; 'a iarray -&gt; int option</b></p>

<p><b>find_index f a</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the array <b>a</b> that satisfies <b>f x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>

<p><i>val find_map</i> : <b>('a -&gt; 'b option) -&gt; 'a iarray -&gt; 'b option</b></p>

<p><b>find_map f a</b> applies <b>f</b> to the elements of <b>a</b> in order, and returns the first result of the form <b>Some v</b> , or <b>None</b> if none exist.</p>

<p><i>val find_mapi</i> : <b>(int -&gt; 'a -&gt; 'b option) -&gt; 'a iarray -&gt; 'b option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

 <h3>Arrays of pairs</h3>
<p><i>val split</i> : <b>('a * 'b) iarray -&gt; 'a iarray * 'b iarray</b></p>

<p><b>split [|(a1,b1); ...; (an,bn)|]</b> is <b>([|a1; ...; an|], [|b1; ...; bn|])</b> .</p>

<p><i>val combine</i> : <b>'a iarray -&gt; 'b iarray -&gt; ('a * 'b) iarray</b></p>

<p><b>combine [|a1; ...; an|] [|b1; ...; bn|]</b> is <b>[|(a1,b1); ...; (an,bn)|]</b> . Raise <b>Invalid_argument</b> if the two immutable arrays have different lengths.</p>

 <h3>Sorting</h3>
<p><i>val sort</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a iarray -&gt; 'a iarray</b></p>
<p>Sort an immutable array in increasing order according to a comparison function. The comparison function must return 0 if its arguments compare as equal, a positive integer if the first is greater, and a negative integer if the first is smaller (see below for a complete specification). For example, <b>compare</b> is a suitable comparison function. The result of calling <b>sort</b> is a fresh immutable array containing the same elements as the original sorted in increasing order. Other than this fresh array, <b>sort</b> is guaranteed to run in constant heap space and (at most) logarithmic stack space.</p>
<p>The current implementation uses Heap Sort. It runs in constant stack space.</p>
<p>Specification of the comparison function: Let <b>a</b> be the immutable array and <b>cmp</b> the comparison function. The following must be true for all <b>x</b> , <b>y</b> , <b>z</b> in <b>a</b> :</p>
<p>- <b>cmp x y</b> &gt; 0 if and only if <b>cmp y x</b> &lt; 0</p>
<p>- if <b>cmp x y</b> &gt;= 0 and <b>cmp y z</b> &gt;= 0 then <b>cmp x z</b> &gt;= 0</p>
<p>The result of <b>sort</b> , which we'll call <b>a'</b> , contains the same elements as <b>a</b> , reordered in such a way that for all i and j valid indices of <b>a</b> (or equivalently, of <b>a'</b> ):</p>
<p>- <b>cmp (get a' i) (get a' j)</b> &gt;= 0 if and only if i &gt;= j</p>

<p><i>val stable_sort</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a iarray -&gt; 'a iarray</b></p>
<p>Same as <b>Iarray.sort</b> , but the sorting algorithm is stable (i.e. elements that compare equal are kept in their original order) and not guaranteed to run in constant heap space.</p>
<p>The current implementation uses Merge Sort. It uses a temporary array of length <b>n/2</b> , where <b>n</b> is the length of the immutable array. It is usually faster than the current implementation of <b>Iarray.sort</b> .</p>

<p><i>val fast_sort</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a iarray -&gt; 'a iarray</b></p>
<p>Same as <b>Iarray.sort</b> or <b>Iarray.stable_sort</b> , whichever is faster on typical input.</p>

 <h3>Iterators</h3>
<p><i>val to_seq</i> : <b>'a iarray -&gt; 'a Seq.t</b></p>
<p>Iterate on the immutable array, in increasing order.</p>

<p><i>val to_seqi</i> : <b>'a iarray -&gt; (int * 'a) Seq.t</b></p>
<p>Iterate on the immutable array, in increasing order, yielding indices along elements.</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a iarray</b></p>
<p>Create an immutable array from the generator</p>
