---
title: "Float.ArrayLabels(3)"
name: "float-arraylabels"
section: "3"
letter: "f"
url: "/docs/linux/man/3-float-arraylabels/"
description: "Float.ArrayLabels – Float arrays with packed representation (labeled functions)."
---

<p>Float.ArrayLabels – Float arrays with packed representation (labeled functions).</p> <h2>Module</h2>
<p>Module Float.ArrayLabels</p> <h2>Documentation</h2>
<p>Module <b>ArrayLabels</b> <br/> : <b>sig end</b></p>

<p>Float arrays with packed representation (labeled functions).</p>

<p><i>type t</i> = <b>floatarray</b></p>

<p>The type of float arrays with packed representation.</p>

<p><b>Since</b> 4.08</p>

<p><i>val length</i> : <b>t -&gt; int</b></p>
<p>Return the length (number of elements) of the given floatarray.</p>

<p><i>val get</i> : <b>t -&gt; int -&gt; float</b></p>

<p><b>get a n</b> returns the element number <b>n</b> of floatarray <b>a</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is outside the range 0 to <b>(length a - 1)</b> .</p>

<p><i>val set</i> : <b>t -&gt; int -&gt; float -&gt; unit</b></p>

<p><b>set a n x</b> modifies floatarray <b>a</b> in place, replacing element number <b>n</b> with <b>x</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is outside the range 0 to <b>(length a - 1)</b> .</p>

<p><i>val make</i> : <b>int -&gt; float -&gt; t</b></p>

<p><b>make n x</b> returns a fresh floatarray of length <b>n</b> , initialized with <b>x</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_floatarray_length</b> .</p>

<p><i>val create</i> : <b>int -&gt; t</b></p>

<p><b>create n</b> returns a fresh floatarray of length <b>n</b> , with uninitialized data.</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_floatarray_length</b> .</p>

<p><i>val init</i> : <b>int -&gt; f:(int -&gt; float) -&gt; t</b></p>

<p><b>init n ~f</b> returns a fresh floatarray of length <b>n</b> , with element number <b>i</b> initialized to the result of <b>f i</b> . In other terms, <b>init n ~f</b> tabulates the results of <b>f</b> applied to the integers <b>0</b> to <b>n-1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_floatarray_length</b> .</p>

<p><i>val make_matrix</i> : <b>dimx:int -&gt; dimy:int -&gt; float -&gt; t array</b></p>

<p><b>make_matrix ~dimx ~dimy e</b> returns a two-dimensional array (an array of arrays) with first dimension <b>dimx</b> and second dimension <b>dimy</b> , where all elements are initialized with <b>e</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>dimx</b> or <b>dimy</b> is negative or greater than <b>Sys.max_floatarray_length</b> .</p>

<p><i>val init_matrix</i> : <b>dimx:int -&gt; dimy:int -&gt; f:(int -&gt; int -&gt; float) -&gt; t array</b></p>

<p><b>init_matrix ~dimx ~dimy ~f</b> returns a two-dimensional array (an array of arrays) with first dimension <b>dimx</b> and second dimension <b>dimy</b> , where the element at index ( <b>x,y</b> ) is initialized with <b>f x y</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>dimx</b> or <b>dimy</b> is negative or greater than <b>Sys.max_floatarray_length</b> .</p>

<p><i>val append</i> : <b>t -&gt; t -&gt; t</b></p>

<p><b>append v1 v2</b> returns a fresh floatarray containing the concatenation of the floatarrays <b>v1</b> and <b>v2</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>length v1 + length v2 &gt; Sys.max_floatarray_length</b> .</p>

<p><i>val concat</i> : <b>t list -&gt; t</b></p>
<p>Same as <b>Float.ArrayLabels.append</b> , but concatenates a list of floatarrays.</p>

<p><i>val sub</i> : <b>t -&gt; pos:int -&gt; len:int -&gt; t</b></p>

<p><b>sub a ~pos ~len</b> returns a fresh floatarray of length <b>len</b> , containing the elements number <b>pos</b> to <b>pos + len - 1</b> of floatarray <b>a</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid subarray of <b>a</b> ; that is, if <b>pos &lt; 0</b> , or <b>len &lt; 0</b> , or <b>pos + len &gt; length a</b> .</p>

<p><i>val copy</i> : <b>t -&gt; t</b></p>

<p><b>copy a</b> returns a copy of <b>a</b> , that is, a fresh floatarray containing the same elements as <b>a</b> .</p>

<p><i>val fill</i> : <b>t -&gt; pos:int -&gt; len:int -&gt; float -&gt; unit</b></p>

<p><b>fill a ~pos ~len x</b> modifies the floatarray <b>a</b> in place, storing <b>x</b> in elements number <b>pos</b> to <b>pos + len - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>pos</b> and <b>len</b> do not designate a valid subarray of <b>a</b> .</p>

<p><i>val blit</i> : <b>src:t -&gt;</b> <b>src_pos:int -&gt; dst:t -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>

<p><b>blit ~src ~src_pos ~dst ~dst_pos ~len</b> copies <b>len</b> elements from floatarray <b>src</b> , starting at element number <b>src_pos</b> , to floatarray <b>dst</b> , starting at element number <b>dst_pos</b> . It works correctly even if <b>src</b> and <b>dst</b> are the same floatarray, and the source and destination chunks overlap.</p>

<p><b>Raises Invalid_argument</b> if <b>src_pos</b> and <b>len</b> do not designate a valid subarray of <b>src</b> , or if <b>dst_pos</b> and <b>len</b> do not designate a valid subarray of <b>dst</b> .</p>

<p><i>val to_list</i> : <b>t -&gt; float list</b></p>

<p><b>to_list a</b> returns the list of all the elements of <b>a</b> .</p>

<p><i>val of_list</i> : <b>float list -&gt; t</b></p>

<p><b>of_list l</b> returns a fresh floatarray containing the elements of <b>l</b> .</p>

<p><b>Raises Invalid_argument</b> if the length of <b>l</b> is greater than <b>Sys.max_floatarray_length</b> .</p>

 <h3>Comparison</h3>
<p><i>val equal</i> : <b>eq:(float -&gt; float -&gt; bool) -&gt;</b> <b>t -&gt; t -&gt; bool</b></p>

<p><b>equal eq a b</b> is <b>true</b> if and only if <b>a</b> and <b>b</b> have the same length <b>n</b> and for all <b>i</b> in [ <b>0</b> ; <b>n-1</b> ], <b>eq a.(i) b.(i)</b> is <b>true</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val compare</i> : <b>cmp:(float -&gt; float -&gt; int) -&gt;</b> <b>t -&gt; t -&gt; int</b></p>

<p><b>compare cmp a b</b> compares <b>a</b> and <b>b</b> according to the shortlex order, that is, shorter arrays are smaller and equal-sized arrays are compared in lexicographic order using <b>cmp</b> to compare elements.</p>

<p><b>Since</b> 5.4</p>

 <h3>Iterators</h3>
<p><i>val iter</i> : <b>f:(float -&gt; unit) -&gt; t -&gt; unit</b></p>

<p><b>iter ~f a</b> applies function <b>f</b> in turn to all the elements of <b>a</b> . It is equivalent to <b>f a.(0); f a.(1); ...; f a.(length a - 1); ()</b> .</p>

<p><i>val iteri</i> : <b>f:(int -&gt; float -&gt; unit) -&gt; t -&gt; unit</b></p>
<p>Same as <b>Float.ArrayLabels.iter</b> , but the function is applied with the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val map</i> : <b>f:(float -&gt; float) -&gt; t -&gt; t</b></p>

<p><b>map ~f a</b> applies function <b>f</b> to all the elements of <b>a</b> , and builds a floatarray with the results returned by <b>f</b> .</p>

<p><i>val map_inplace</i> : <b>f:(float -&gt; float) -&gt; t -&gt; unit</b></p>

<p><b>map_inplace f a</b> applies function <b>f</b> to all elements of <b>a</b> , and updates their values in place.</p>

<p><b>Since</b> 5.1</p>

<p><i>val mapi</i> : <b>f:(int -&gt; float -&gt; float) -&gt; t -&gt; t</b></p>
<p>Same as <b>Float.ArrayLabels.map</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><i>val mapi_inplace</i> : <b>f:(int -&gt; float -&gt; float) -&gt; t -&gt; unit</b></p>
<p>Same as <b>Float.ArrayLabels.map_inplace</b> , but the function is applied to the index of the element as first argument, and the element itself as second argument.</p>

<p><b>Since</b> 5.1</p>

<p><i>val fold_left</i> : <b>f:('acc -&gt; float -&gt; 'acc) -&gt; init:'acc -&gt; t -&gt; 'acc</b></p>

<p><b>fold_left ~f x ~init</b> computes <b>f (... (f (f x init.(0)) <a href="/docs/linux/man/1-init/">init.</a>(1)) ...) init.(n-1)</b> , where <b>n</b> is the length of the floatarray <b>init</b> .</p>

<p><i>val fold_right</i> : <b>f:(float -&gt; 'acc -&gt; 'acc) -&gt; t -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold_right f a init</b> computes <b>f a.(0) (f a.(1) ( ... (f a.(n-1) init) ...))</b> , where <b>n</b> is the length of the floatarray <b>a</b> .</p>

 <h3>Iterators on two arrays</h3>
<p><i>val iter2</i> : <b>f:(float -&gt; float -&gt; unit) -&gt;</b> <b>t -&gt; t -&gt; unit</b></p>

<p><b>Array.iter2 ~f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> .</p>

<p><b>Raises Invalid_argument</b> if the floatarrays are not the same size.</p>

<p><i>val map2</i> : <b>f:(float -&gt; float -&gt; float) -&gt;</b> <b>t -&gt; t -&gt; t</b></p>

<p><b>map2 ~f a b</b> applies function <b>f</b> to all the elements of <b>a</b> and <b>b</b> , and builds a floatarray with the results returned by <b>f</b> : <b>[| f a.(0) b.(0); ...; f a.(length a - 1) b.(length b - 1)|]</b> .</p>

<p><b>Raises Invalid_argument</b> if the floatarrays are not the same size.</p>

 <h3>Array scanning</h3>
<p><i>val for_all</i> : <b>f:(float -&gt; bool) -&gt; t -&gt; bool</b></p>

<p><b>for_all ~f [|a1; ...; an|]</b> checks if all elements of the floatarray satisfy the predicate <b>f</b> . That is, it returns <b>(f a1) &amp;&amp; (f a2) &amp;&amp; ... &amp;&amp; (f an)</b> .</p>

<p><i>val exists</i> : <b>f:(float -&gt; bool) -&gt; t -&gt; bool</b></p>

<p><b>exists f [|a1; ...; an|]</b> checks if at least one element of the floatarray satisfies the predicate <b>f</b> . That is, it returns <b>(f a1) || (f a2) || ... || (f an)</b> .</p>

<p><i>val mem</i> : <b>float -&gt; set:t -&gt; bool</b></p>

<p><b>mem a ~set</b> is true if and only if there is an element of <b>set</b> that is structurally equal to <b>a</b> , i.e. there is an <b>x</b> in <b>set</b> such that <b>compare a x = 0</b> .</p>

<p><i>val mem_ieee</i> : <b>float -&gt; set:t -&gt; bool</b></p>
<p>Same as <b>Float.ArrayLabels.mem</b> , but uses IEEE equality instead of structural equality.</p>

 <h3>Array searching</h3>
<p><i>val find_opt</i> : <b>f:(float -&gt; bool) -&gt; t -&gt; float option</b></p>

<p><i>val find_index</i> : <b>f:(float -&gt; bool) -&gt; t -&gt; int option</b></p>

<p><b>find_index ~f a</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the array <b>a</b> that satisfies <b>f x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>

<p><b>Since</b> 5.1</p>

<p><i>val find_map</i> : <b>f:(float -&gt; 'a option) -&gt; t -&gt; 'a option</b></p>

<p><i>val find_mapi</i> : <b>f:(int -&gt; float -&gt; 'a option) -&gt; t -&gt; 'a option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 5.1</p>

 <h3>Sorting and shuffling</h3>
<p><i>val sort</i> : <b>cmp:(float -&gt; float -&gt; int) -&gt; t -&gt; unit</b></p>
<p>Sort a floatarray in increasing order according to a comparison function. The comparison function must return 0 if its arguments compare as equal, a positive integer if the first is greater, and a negative integer if the first is smaller (see below for a complete specification). For example, <b>compare</b> is a suitable comparison function. After calling <b>sort</b> , the array is sorted in place in increasing order. <b>sort</b> is guaranteed to run in constant heap space and (at most) logarithmic stack space.</p>
<p>The current implementation uses Heap Sort. It runs in constant stack space.</p>
<p>Specification of the comparison function: Let <b>a</b> be the floatarray and <b>cmp</b> the comparison function. The following must be true for all <b>x</b> , <b>y</b> , <b>z</b> in <b>a</b> :</p>
<p>- <b>cmp x y</b> &gt; 0 if and only if <b>cmp y x</b> &lt; 0</p>
<p>- if <b>cmp x y</b> &gt;= 0 and <b>cmp y z</b> &gt;= 0 then <b>cmp x z</b> &gt;= 0</p>
<p>When <b>sort</b> returns, <b>a</b> contains the same elements as before, reordered in such a way that for all i and j valid indices of <b>a</b> :</p>
<p>- <b>cmp a.(i) a.(j)</b> &gt;= 0 if i &gt;= j</p>

<p><i>val stable_sort</i> : <b>cmp:(float -&gt; float -&gt; int) -&gt; t -&gt; unit</b></p>
<p>Same as <b>Float.ArrayLabels.sort</b> , but the sorting algorithm is stable (i.e. elements that compare equal are kept in their original order) and not guaranteed to run in constant heap space.</p>
<p>The current implementation uses Merge Sort. It uses a temporary floatarray of length <b>n/2</b> , where <b>n</b> is the length of the floatarray. It is usually faster than the current implementation of <b>Float.ArrayLabels.sort</b> .</p>

<p><i>val fast_sort</i> : <b>cmp:(float -&gt; float -&gt; int) -&gt; t -&gt; unit</b></p>
<p>Same as <b>Float.ArrayLabels.sort</b> or <b>Float.ArrayLabels.stable_sort</b> , whichever is faster on typical input.</p>

<p><i>val shuffle</i> : <b>rand:(int -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>shuffle ~rand a</b> randomly permutes <b>a</b> 's elements using <b>rand</b> for randomness. The distribution of permutations is uniform.</p>

<p><b>rand</b> must be such that a call to <b>rand n</b> returns a uniformly distributed random number in the range [ <b>0</b> ; <b>n-1</b> ]. <b>Random.int</b> can be used for this (do not forget to <b>Random.self_init</b> the generator).</p>

<p><b>Since</b> 5.2</p>

 <h3>Float arrays and Sequences</h3>
<p><i>val to_seq</i> : <b>t -&gt; float Seq.t</b></p>
<p>Iterate on the floatarray, in increasing order. Modifications of the floatarray during iteration will be reflected in the sequence.</p>

<p><i>val to_seqi</i> : <b>t -&gt; (int * float) Seq.t</b></p>
<p>Iterate on the floatarray, in increasing order, yielding indices along elements. Modifications of the floatarray during iteration will be reflected in the sequence.</p>

<p><i>val of_seq</i> : <b>float Seq.t -&gt; t</b></p>
<p>Create an array from the generator.</p>

<p><i>val map_to_array</i> : <b>f:(float -&gt; 'a) -&gt; t -&gt; 'a array</b></p>

<p><b>map_to_array ~f a</b> applies function <b>f</b> to all the elements of <b>a</b> , and builds an array with the results returned by <b>f</b> : <b>[| f a.(0); f a.(1); ...; f a.(length a - 1) |]</b> .</p>

<p><i>val map_from_array</i> : <b>f:('a -&gt; float) -&gt; 'a array -&gt; t</b></p>

<p><b>map_from_array ~f a</b> applies function <b>f</b> to all the elements of <b>a</b> , and builds a floatarray with the results returned by <b>f</b> .</p>

 <h3>Arrays and concurrency safety</h3>
<p>Care must be taken when concurrently accessing float arrays from multiple domains: accessing an array will never crash a program, but unsynchronized accesses might yield surprising (non-sequentially-consistent) results.</p>
 <h3>Atomicity</h3>
<p>Every float array operation that accesses more than one array element is not atomic. This includes iteration, scanning, sorting, splitting and combining arrays.</p>
<p>For example, consider the following program:</p>
<pre><b>let size = 100_000_000</b>
  let a = Float.ArrayLabels.make size 1.
  let update a f () =
     Float.ArrayLabels.iteri ~f:(fun i x -&gt; Float.Array.set a i (f x)) a
  let d1 = Domain.spawn (update a (fun x -&gt; x +. 1.))
  let d2 = Domain.spawn (update a (fun x -&gt;  2. *. x +. 1.))
  let () = Domain.join d1; Domain.join d2
  
</pre>
<p>After executing this code, each field of the float array <b>a</b> is either <b>2.</b> , <b>3.</b> , <b>4.</b> or <b>5.</b> . If atomicity is required, then the user must implement their own synchronization (for example, using <b>Mutex.t</b> ).</p>
 <h3>Data races</h3>
<p>If two domains only access disjoint parts of the array, then the observed behaviour is the equivalent to some sequential interleaving of the operations from the two domains.</p>
<p>A data race is said to occur when two domains access the same array element without synchronization and at least one of the accesses is a write. In the absence of data races, the observed behaviour is equivalent to some sequential interleaving of the operations from different domains.</p>
<p>Whenever possible, data races should be avoided by using synchronization to mediate the accesses to the array elements.</p>
<p>Indeed, in the presence of data races, programs will not crash but the observed behaviour may not be equivalent to any sequential interleaving of operations from different domains. Nevertheless, even in the presence of data races, a read operation will return the value of some prior write to that location with a few exceptions.</p>
 <h3>Tearing</h3>
<p>Float arrays have two supplementary caveats in the presence of data races.</p>
<p>First, the blit operation might copy an array byte-by-byte. Data races between such a blit operation and another operation might produce surprising values due to tearing: partial writes interleaved with other operations can create float values that would not exist with a sequential execution.</p>
<p>For instance, at the end of</p>
<pre><b>let zeros = Float.Array.make size 0.</b>
  let max_floats = Float.Array.make size Float.max_float
  let res = Float.Array.copy zeros
  let d1 = Domain.spawn (fun () -&gt; Float.Array.blit zeros 0 res 0 size)
  let d2 = Domain.spawn (fun () -&gt; Float.Array.blit max_floats 0 res 0 size)
  let () = Domain.join d1; Domain.join d2
  
</pre>
<p>the <b>res</b> float array might contain values that are neither <b>0.</b> nor <b>max_float</b> .</p>
<p>Second, on 32-bit architectures, getting or setting a field involves two separate memory accesses. In the presence of data races, the user may observe tearing on any operation.</p>
