---
title: "ArrayLabels(3)"
name: "arraylabels"
section: "3"
letter: "a"
url: "/docs/linux/man/3-arraylabels/"
description: "ArrayLabels – Array operations."
---

<p>ArrayLabels – Array operations.</p> <h2>Module</h2>
<p>Module ArrayLabels</p> <h2>Documentation</h2>
<p>Module <b>ArrayLabels</b> <br/> : <b>sig end</b></p>

<p>Array operations.</p>
<p>The labeled version of this module can be used as described in the <b>StdLabels</b> module.</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a array</b></p>

<p>An alias for the type of arrays.</p>

<p><i>val length</i> : <b>'a array -&gt; int</b></p>
<p>Return the length (number of elements) of the given array.</p>

<p><i>val get</i> : <b>'a array -&gt; int -&gt; 'a</b></p>

<p><b>get a n</b> returns the element number <b>n</b> of array <b>a</b> . The first element has number 0. The last element has number <b>length a - 1</b> . You can also write <b>a.(n)</b> instead of <b>get a n</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is outside the range 0 to <b>(length a - 1)</b> .</p>

<p><i>val set</i> : <b>'a array -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>set a n x</b> modifies array <b>a</b> in place, replacing element number <b>n</b> with <b>x</b> . You can also write <b>a.(n) &lt;- x</b> instead of <b>set a n x</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is outside the range 0 to <b>length a - 1</b> .</p>

<p><i>val make</i> : <b>int -&gt; 'a -&gt; 'a array</b></p>

<p><b>make n x</b> returns a fresh array of length <b>n</b> , initialized with <b>x</b> . All the elements of this new array are initially physically equal to <b>x</b> (in the sense of the <b>==</b> predicate). Consequently, if <b>x</b> is mutable, it is shared among all elements of the array, and modifying <b>x</b> through one of the array entries will modify all other entries at the same time.</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_array_length</b> . If the value of <b>x</b> is a floating-point number, then the maximum size is only <b>Sys.max_array_length / 2</b> .</p>

<p><i>val create_float</i> : <b>int -&gt; float array</b></p>

<p><b>create_float n</b> returns a fresh float array of length <b>n</b> , with uninitialized data.</p>

<p><b>Since</b> 4.03</p>

<p><i>val init</i> : <b>int -&gt; f:(int -&gt; 'a) -&gt; 'a array</b></p>

<p><b>init n ~f</b> returns a fresh array of length <b>n</b> , with element number <b>i</b> initialized to the result of <b>f i</b> . In other terms, <b>init n ~f</b> tabulates the results of <b>f</b> applied in order to the integers <b>0</b> to <b>n-1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_array_length</b> . If the return type of <b>f</b> is <b>float</b> , then the maximum size is only <b>Sys.max_array_length / 2</b> .</p>

<p><i>val make_matrix</i> : <b>dimx:int -&gt; dimy:int -&gt; 'a -&gt; 'a array array</b></p>

<p><b>make_matrix ~dimx ~dimy e</b> returns a two-dimensional array (an array of arrays) with first dimension <b>dimx</b> and second dimension <b>dimy</b> . All the elements of this new matrix are initially physically equal to <b>e</b> . The element ( <b>x,y</b> ) of a matrix <b>m</b> is accessed with the notation <b>m.(x).(y)</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>dimx</b> or <b>dimy</b> is negative or greater than <b>Sys.max_array_length</b> . If the value of <b>e</b> is a floating-point number, then the maximum size is only <b>Sys.max_array_length / 2</b> .</p>

<p><i>val init_matrix</i> : <b>dimx:int -&gt; dimy:int -&gt; f:(int -&gt; int -&gt; 'a) -&gt; 'a array array</b></p>

<p><b>init_matrix ~dimx ~dimy ~f</b> returns a two-dimensional array (an array of arrays) with first dimension <b>dimx</b> and second dimension <b>dimy</b> , where the element at index ( <b>x,y</b> ) is initialized with <b>f x y</b> . The element ( <b>x,y</b> ) of a matrix <b>m</b> is accessed with the notation <b>m.(x).(y)</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>dimx</b> or <b>dimy</b> is negative or greater than <b>Sys.max_array_length</b> . If the return type of <b>f</b> is <b>float</b> , then the maximum size is only <b>Sys.max_array_length / 2</b> .</p>

<p><i>val append</i> : <b>'a array -&gt; 'a array -&gt; 'a array</b></p>

<p><b>append v1 v2</b> returns a fresh array containing the concatenation of the arrays <b>v1</b> and <b>v2</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>length v1 + length v2 &gt; Sys.max_array_length</b> .</p>

<p><i>val concat</i> : <b>'a array list -&gt; 'a array</b></p>
<p>Same as <b>ArrayLabels.append</b> , but concatenates a list of arrays.</p>

<p><i>val sub</i> : <b>'a array -&gt; pos:int -&gt; len:int -&gt; 'a array</b></p>

<p><b>sub a ~pos ~len</b> returns a fresh array of length <b>len</b> , containing the elements number <b>pos</b> to <b>pos + len - 1</b> of array <b>a</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid subarray of <b>a</b> ; that is, if <b>pos &lt; 0</b> , or <b>len &lt; 0</b> , or <b>pos + len &gt; length a</b> .</p>

<p><i>val copy</i> : <b>'a array -&gt; 'a array</b></p>

<p><b>copy a</b> returns a copy of <b>a</b> , that is, a fresh array containing the same elements as <b>a</b> .</p>

<p><i>val fill</i> : <b>'a array -&gt; pos:int -&gt; len:int -&gt; 'a -&gt; unit</b></p>

<p><b>fill a ~pos ~len x</b> modifies the array <b>a</b> in place, storing <b>x</b> in elements number <b>pos</b> to <b>pos + len - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid subarray of <b>a</b> .</p>

<p><i>val blit</i> : <b>src:'a array -&gt; src_pos:int -&gt; dst:'a array -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>

<p><b>blit ~src ~src_pos ~dst ~dst_pos ~len</b> copies <b>len</b> elements from array <b>src</b> , starting at element number <b>src_pos</b> , to array <b>dst</b> , starting at element number <b>dst_pos</b> . It works correctly even if <b>src</b> and <b>dst</b> are the same array, and the source and destination chunks overlap.</p>

<p><b>Raises Invalid_argument</b> if <b>src_pos</b> and <b>len</b> do not designate a valid subarray of <b>src</b> , or if <b>dst_pos</b> and <b>len</b> do not designate a valid subarray of <b>dst</b> .</p>

<p><i>val to_list</i> : <b>'a array -&gt; 'a list</b></p>

<p><b>to_list a</b> returns the list of all the elements of <b>a</b> .</p>

<p><i>val of_list</i> : <b>'a list -&gt; 'a array</b></p>

<p><b>of_list l</b> returns a fresh array containing the elements of <b>l</b> .</p>

<p><b>Raises Invalid_argument</b> if the length of <b>l</b> is greater than <b>Sys.max_array_length</b> .</p>

 <h3>Comparison</h3>
<p><i>val equal</i> : <b>eq:('a -&gt; 'a -&gt; bool) -&gt; 'a array -&gt; 'a array -&gt; bool</b></p>

<p><b>equal eq a b</b> is <b>true</b> if and only if <b>a</b> and <b>b</b> have the same length <b>n</b> and for all <b>i</b> in [ <b>0</b> ; <b>n-1</b> ], <b>eq a.(i) b.(i)</b> is <b>true</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val compare</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a array -&gt; 'a array -&gt; int</b></p>

<p><b>compare cmp a b</b> compares <b>a</b> and <b>b</b> according to the shortlex order, that is, shorter arrays are smaller and equal-sized arrays are compared in lexicographic order using <b>cmp</b> to compare elements.</p>

<p><b>Since</b> 5.4</p>

 <h3>Iterators</h3>
<p><i>val iter</i> : <b>f:('a -&gt; unit) -&gt; 'a array -&gt; unit</b></p>

<p><b>iter ~f a</b> applies function <b>f</b> in turn to all the elements of <b>a</b> . It is equivalent to <b>f a.(0); f a.(1); ...; f a.(length a - 1); ()</b> .</p>

<p><i>val iteri</i> : <b>f:(int -&gt; 'a -&gt; unit) -&gt; 'a array -&gt; unit</b></p>
<p>Same as <b>ArrayLabels.iter</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val map</i> : <b>f:('a -&gt; 'b) -&gt; 'a array -&gt; 'b array</b></p>

<p><b>map ~f a</b> applies function <b>f</b> to all the elements of <b>a</b> , and builds an array with the results returned by <b>f</b> : <b>[| f a.(0); f a.(1); ...; f a.(length a - 1) |]</b> .</p>

<p><i>val map_inplace</i> : <b>f:('a -&gt; 'a) -&gt; 'a array -&gt; unit</b></p>

<p><b>map_inplace ~f a</b> applies function <b>f</b> to all elements of <b>a</b> , and updates their values in place.</p>

<p><b>Since</b> 5.1</p>

<p><i>val mapi</i> : <b>f:(int -&gt; 'a -&gt; 'b) -&gt; 'a array -&gt; 'b array</b></p>
<p>Same as <b>ArrayLabels.map</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val mapi_inplace</i> : <b>f:(int -&gt; 'a -&gt; 'a) -&gt; 'a array -&gt; unit</b></p>
<p>Same as <b>ArrayLabels.map_inplace</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><b>Since</b> 5.1</p>

<p><i>val fold_left</i> : <b>f:('acc -&gt; 'a -&gt; 'acc) -&gt; init:'acc -&gt; 'a array -&gt; 'acc</b></p>

<p><b>fold_left ~f ~init a</b> computes <b>f (... (f (f init a.(0)) a.(1)) ...) a.(n-1)</b> , where <b>n</b> is the length of the array <b>a</b> .</p>

<p><i>val fold_left_map</i> : <b>f:('acc -&gt; 'a -&gt; 'acc * 'b) -&gt; init:'acc -&gt; 'a array -&gt; 'acc * 'b array</b></p>

<p><b>fold_left_map</b> is a combination of <b>ArrayLabels.fold_left</b> and <b>ArrayLabels.map</b> that threads an accumulator through calls to <b>f</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val fold_right</i> : <b>f:('a -&gt; 'acc -&gt; 'acc) -&gt; 'a array -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right ~f a ~init</b> computes <b>f a.(0) (f a.(1) ( ... (f a.(n-1) init) ...))</b> , where <b>n</b> is the length of the array <b>a</b> .</p>

 <h3>Iterators on two arrays</h3>
<p><i>val iter2</i> : <b>f:('a -&gt; 'b -&gt; unit) -&gt; 'a array -&gt; 'b array -&gt; unit</b></p>

<p><b>iter2 ~f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> .</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if the arrays are not the same size.</p>

<p><i>val map2</i> : <b>f:('a -&gt; 'b -&gt; 'c) -&gt; 'a array -&gt; 'b array -&gt; 'c array</b></p>

<p><b>map2 ~f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> , and builds an array with the results returned by <b>f</b> : <b>[| f a.(0) b.(0); ...; f a.(length a - 1) b.(length b - 1)|]</b> .</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if the arrays are not the same size.</p>

 <h3>Array scanning</h3>
<p><i>val for_all</i> : <b>f:('a -&gt; bool) -&gt; 'a array -&gt; bool</b></p>

<p><b>for_all ~f [|a1; ...; an|]</b> checks if all elements of the array satisfy the predicate <b>f</b> . That is, it returns <b>(f a1) &amp;&amp; (f a2) &amp;&amp; ... &amp;&amp; (f an)</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val exists</i> : <b>f:('a -&gt; bool) -&gt; 'a array -&gt; bool</b></p>

<p><b>exists ~f [|a1; ...; an|]</b> checks if at least one element of the array satisfies the predicate <b>f</b> . That is, it returns <b>(f a1) || (f a2) || ... || (f an)</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val for_all2</i> : <b>f:('a -&gt; 'b -&gt; bool) -&gt; 'a array -&gt; 'b array -&gt; bool</b></p>
<p>Same as <b>ArrayLabels.for_all</b> , but for a two-argument predicate.</p>

<p><b>Since</b> 4.11</p>

<p><b>Raises Invalid_argument</b> if the two arrays have different lengths.</p>

<p><i>val exists2</i> : <b>f:('a -&gt; 'b -&gt; bool) -&gt; 'a array -&gt; 'b array -&gt; bool</b></p>
<p>Same as <b>ArrayLabels.exists</b> , but for a two-argument predicate.</p>

<p><b>Since</b> 4.11</p>

<p><b>Raises Invalid_argument</b> if the two arrays have different lengths.</p>

<p><i>val mem</i> : <b>'a -&gt; set:'a array -&gt; bool</b></p>

<p><b>mem a ~set</b> is true if and only if <b>a</b> is structurally equal to an element of <b>set</b> (i.e. there is an <b>x</b> in <b>set</b> such that <b>compare a x = 0</b> ).</p>

<p><b>Since</b> 4.03</p>

<p><i>val memq</i> : <b>'a -&gt; set:'a array -&gt; bool</b></p>
<p>Same as <b>ArrayLabels.mem</b> , but uses physical equality instead of structural equality to compare array elements.</p>

<p><b>Since</b> 4.03</p>

<p><i>val find_opt</i> : <b>f:('a -&gt; bool) -&gt; 'a array -&gt; 'a option</b></p>

<p><b>find_opt ~f a</b> returns the first element of the array <b>a</b> that satisfies the predicate <b>f</b> , or <b>None</b> if there is no value that satisfies <b>f</b> in the array <b>a</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val find_index</i> : <b>f:('a -&gt; bool) -&gt; 'a array -&gt; int option</b></p>

<p><b>find_index ~f a</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the array <b>a</b> that satisfies <b>f x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>

<p><b>Since</b> 5.1</p>

<p><i>val find_map</i> : <b>f:('a -&gt; 'b option) -&gt; 'a array -&gt; 'b option</b></p>

<p><b>find_map ~f a</b> applies <b>f</b> to the elements of <b>a</b> in order, and returns the first result of the form <b>Some v</b> , or <b>None</b> if none exist.</p>

<p><b>Since</b> 4.13</p>

<p><i>val find_mapi</i> : <b>f:(int -&gt; 'a -&gt; 'b option) -&gt; 'a array -&gt; 'b option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 5.1</p>

 <h3>Arrays of pairs</h3>
<p><i>val split</i> : <b>('a * 'b) array -&gt; 'a array * 'b array</b></p>

<p><b>split [|(a1,b1); ...; (an,bn)|]</b> is <b>([|a1; ...; an|], [|b1; ...; bn|])</b> .</p>

<p><b>Since</b> 4.13</p>

<p><i>val combine</i> : <b>'a array -&gt; 'b array -&gt; ('a * 'b) array</b></p>

<p><b>combine [|a1; ...; an|] [|b1; ...; bn|]</b> is <b>[|(a1,b1); ...; (an,bn)|]</b> . Raise <b>Invalid_argument</b> if the two arrays have different lengths.</p>

<p><b>Since</b> 4.13</p>

 <h3>Sorting and shuffling</h3>
<p><i>val sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a array -&gt; unit</b></p>
<p>Sort an array in increasing order according to a comparison function. The comparison function must return 0 if its arguments compare as equal, a positive integer if the first is greater, and a negative integer if the first is smaller (see below for a complete specification). For example, <b>compare</b> is a suitable comparison function. After calling <b>sort</b> , the array is sorted in place in increasing order. <b>sort</b> is guaranteed to run in constant heap space and (at most) logarithmic stack space.</p>
<p>The current implementation uses Heap Sort. It runs in constant stack space.</p>
<p>Specification of the comparison function: Let <b>a</b> be the array and <b>cmp</b> the comparison function. The following must be true for all <b>x</b> , <b>y</b> , <b>z</b> in <b>a</b> :</p>
<p>- <b>cmp x y</b> &gt; 0 if and only if <b>cmp y x</b> &lt; 0</p>
<p>- if <b>cmp x y</b> &gt;= 0 and <b>cmp y z</b> &gt;= 0 then <b>cmp x z</b> &gt;= 0</p>
<p>When <b>sort</b> returns, <b>a</b> contains the same elements as before, reordered in such a way that for all i and j valid indices of <b>a</b> :</p>
<p>- <b>cmp a.(i) a.(j)</b> &gt;= 0 if i &gt;= j</p>

<p><i>val stable_sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a array -&gt; unit</b></p>
<p>Same as <b>ArrayLabels.sort</b> , but the sorting algorithm is stable (i.e. elements that compare equal are kept in their original order) and not guaranteed to run in constant heap space.</p>
<p>The current implementation uses Merge Sort. It uses a temporary array of length <b>n/2</b> , where <b>n</b> is the length of the array. It is usually faster than the current implementation of <b>ArrayLabels.sort</b> .</p>

<p><i>val fast_sort</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt; 'a array -&gt; unit</b></p>
<p>Same as <b>ArrayLabels.sort</b> or <b>ArrayLabels.stable_sort</b> , whichever is faster on typical input.</p>

<p><i>val shuffle</i> : <b>rand:(int -&gt; int) -&gt; 'a array -&gt; unit</b></p>

<p><b>shuffle ~rand a</b> randomly permutes <b>a</b> 's element using <b>rand</b> for randomness. The distribution of permutations is uniform.</p>

<p><b>rand</b> must be such that a call to <b>rand n</b> returns a uniformly distributed random number in the range [ <b>0</b> ; <b>n-1</b> ]. <b>Random.int</b> can be used for this (do not forget to <b>Random.self_init</b> the generator).</p>

<p><b>Since</b> 5.2</p>

 <h3>Arrays and Sequences</h3>
<p><i>val to_seq</i> : <b>'a array -&gt; 'a Seq.t</b></p>
<p>Iterate on the array, in increasing order. Modifications of the array during iteration will be reflected in the sequence.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seqi</i> : <b>'a array -&gt; (int * 'a) Seq.t</b></p>
<p>Iterate on the array, in increasing order, yielding indices along elements. Modifications of the array during iteration will be reflected in the sequence.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a array</b></p>
<p>Create an array from the generator</p>

<p><b>Since</b> 4.07</p>

 <h3>Arrays and concurrency safety</h3>
<p>Care must be taken when concurrently accessing arrays from multiple domains: accessing an array will never crash a program, but unsynchronized accesses might yield surprising (non-sequentially-consistent) results.</p>
 <h3>Atomicity</h3>
<p>Every array operation that accesses more than one array element is not atomic. This includes iteration, scanning, sorting, splitting and combining arrays.</p>
<p>For example, consider the following program:</p>
<pre><b>let size = 100_000_000</b>
let a = ArrayLabels.make size 1
let d1 = Domain.spawn (fun () -&gt;
   ArrayLabels.iteri ~f:(fun i x -&gt; a.(i) &lt;- x + 1) a
)
let d2 = Domain.spawn (fun () -&gt;
  ArrayLabels.iteri ~f:(fun i x -&gt; a.(i) &lt;- 2 * x + 1) a
)
let () = Domain.join d1; Domain.join d2
</pre>
<p>After executing this code, each field of the array <b>a</b> is either <b>2</b> , <b>3</b> , <b>4</b> or <b>5</b> . If atomicity is required, then the user must implement their own synchronization (for example, using <b>Mutex.t</b> ).</p>
 <h3>Data races</h3>
<p>If two domains only access disjoint parts of the array, then the observed behaviour is the equivalent to some sequential interleaving of the operations from the two domains.</p>
<p>A data race is said to occur when two domains access the same array element without synchronization and at least one of the accesses is a write. In the absence of data races, the observed behaviour is equivalent to some sequential interleaving of the operations from different domains.</p>
<p>Whenever possible, data races should be avoided by using synchronization to mediate the accesses to the array elements.</p>
<p>Indeed, in the presence of data races, programs will not crash but the observed behaviour may not be equivalent to any sequential interleaving of operations from different domains. Nevertheless, even in the presence of data races, a read operation will return the value of some prior write to that location (with a few exceptions for float arrays).</p>
 <h3>Float arrays</h3>
<p>Float arrays have two supplementary caveats in the presence of data races.</p>
<p>First, the blit operation might copy an array byte-by-byte. Data races between such a blit operation and another operation might produce surprising values due to tearing: partial writes interleaved with other operations can create float values that would not exist with a sequential execution.</p>
<p>For instance, at the end of</p>
<pre><b>let zeros = Array.make size 0.</b>
let max_floats = Array.make size Float.max_float
let res = Array.copy zeros
let d1 = Domain.spawn (fun () -&gt; Array.blit zeros 0 res 0 size)
let d2 = Domain.spawn (fun () -&gt; Array.blit max_floats 0 res 0 size)
let () = Domain.join d1; Domain.join d2
</pre><p>the <b>res</b> array might contain values that are neither <b>0.</b> nor <b>max_float</b> .</p><p>Second, on 32-bit architectures, getting or setting a field involves two separate memory accesses. In the presence of data races, the user may observe tearing on any operation.</p>
