---
title: "Dynarray(3)"
name: "dynarray"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynarray/"
description: "Dynarray – Dynamic arrays."
---

<p>Dynarray – Dynamic arrays.</p> <h2>Module</h2>
<p>Module Dynarray</p> <h2>Documentation</h2>
<p>Module <b>Dynarray</b> <br/> : <b>sig end</b></p>

<p>Dynamic arrays.</p>
<p>The <b>Array</b> module provide arrays of fixed length. <b>Dynarray</b> provides arrays whose length can change over time, by adding or removing elements at the end of the array.</p>
<p>This is typically used to accumulate elements whose number is not known in advance or changes during computation, while also providing fast access to elements at arbitrary indices.</p>

<pre>    let dynarray_of_list li =
      let arr = Dynarray.create () in
      List.iter (fun v -&gt; Dynarray.add_last arr v) li;
      arr
</pre>
<p>The <b>Buffer</b> module provides similar features, but it is specialized for accumulating characters into a dynamically-resized string.</p>
<p>The <b>Stack</b> module provides a last-in first-out data structure that can be easily implemented on top of dynamic arrays.</p>

<p><b>Since</b> 5.2</p>

<p><b>Alert unsynchronized_access.</b> Unsynchronized accesses to dynamic arrays are a programming error.</p>

<p>Unsynchronized accesses</p>
<p>Concurrent accesses to dynamic arrays must be synchronized (for instance with a <b>Mutex.t</b> ). Unsynchronized accesses to a dynamic array are a programming error that may lead to an invalid dynamic array state, on which some operations would fail with an <b>Invalid_argument</b> exception.</p> <h3>Dynamic arrays</h3>
<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>A dynamic array containing values of type <b>'a</b> .</p>
<p>A dynamic array <b>a</b> provides constant-time <b>get</b> and <b>set</b> operations on indices between <b>0</b> and <b>Dynarray.length a - 1</b> included. Its <b>Dynarray.length</b> may change over time by adding or removing elements to the end of the array.</p>
<p>We say that an index into a dynarray <b>a</b> is valid if it is in <b>0 .. length a - 1</b> and invalid otherwise.</p>

<p><i>val create</i> : <b>unit -&gt; 'a t</b></p>

<p><b>create ()</b> is a new, empty array.</p>

<p><i>val make</i> : <b>int -&gt; 'a -&gt; 'a t</b></p>

<p><b>make n x</b> is a new array of length <b>n</b> , filled with <b>x</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_array_length</b> .</p>

<p><i>val init</i> : <b>int -&gt; (int -&gt; 'a) -&gt; 'a t</b></p>

<p><b>init n f</b> is a new array <b>a</b> of length <b>n</b> , such that <b>get a i</b> is <b>f i</b> . In other words, the elements of <b>a</b> are <b>f 0</b> , then <b>f 1</b> , then <b>f 2</b> ... and <b>f (n - 1)</b> last, evaluated in that order.</p>
<p>This is similar to <b>Array.init</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> or <b>n &gt; Sys.max_array_length</b> .</p>

<p><i>val get</i> : <b>'a t -&gt; int -&gt; 'a</b></p>

<p><b>get a i</b> is the <b>i</b> -th element of <b>a</b> , starting with index <b>0</b> .</p>

<p><b>Raises Invalid_argument</b> if the index is invalid</p>

<p><i>val set</i> : <b>'a t -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>set a i x</b> sets the <b>i</b> -th element of <b>a</b> to be <b>x</b> .</p>

<p><b>i</b> must be a valid index. <b>set</b> does not add new elements to the array -- see <b>Dynarray.add_last</b> to add an element.</p>

<p><b>Raises Invalid_argument</b> if the index is invalid.</p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><b>length a</b> is the number of elements in the array.</p>

<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>

<p><b>is_empty a</b> is <b>true</b> if <b>a</b> is empty, that is, if <b>length a = 0</b> .</p>

<p><i>val get_last</i> : <b>'a t -&gt; 'a</b></p>

<p><b>get_last a</b> is the element of <b>a</b> at index <b>length a - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>a</b> is empty.</p>

<p><i>val find_last</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>find_last a</b> is <b>None</b> if <b>a</b> is empty and <b>Some (get_last a)</b> otherwise.</p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><b>copy a</b> is a shallow copy of <b>a</b> , a new array containing the same elements as <b>a</b> .</p>

 <h3>Adding elements</h3>
<p>Note: all operations adding elements raise <b>Invalid_argument</b> if the length needs to grow beyond <b>Sys.max_array_length</b> .</p>
<p><i>val add_last</i> : <b>'a t -&gt; 'a -&gt; unit</b></p>

<p><b>add_last a x</b> adds the element <b>x</b> at the end of the array <b>a</b> .</p>

<p><i>val append_array</i> : <b>'a t -&gt; 'a array -&gt; unit</b></p>

<p><b>append_array a b</b> adds all elements of <b>b</b> at the end of <b>a</b> , in the order they appear in <b>b</b> .</p>
<p>For example:</p>
<pre>      let a = Dynarray.of_list [1;2] in
      Dynarray.append_array a [|3; 4|];
      assert (Dynarray.to_list a = [1; 2; 3; 4])
    
</pre>

<p><i>val append_list</i> : <b>'a t -&gt; 'a list -&gt; unit</b></p>
<p>Like <b>Dynarray.append_array</b> but with a list.</p>

<p><i>val append</i> : <b>'a t -&gt; 'a t -&gt; unit</b></p>

<p><b>append a b</b> is like <b>append_array a b</b> , but <b>b</b> is itself a dynamic array instead of a fixed-size array.</p>
<p>Warning: <b>append a a</b> is a programming error because it iterates on <b>a</b> and adds elements to it at the same time -- see the <b>Dynarray.iteration</b> section below. It fails with <b>Invalid_argument</b> . If you really want to append a copy of <b>a</b> to itself, you can use <b>Dynarray.append_array a (Dynarray.to_array a)</b> which copies <b>a</b> into a temporary array.</p>

<p><i>val append_seq</i> : <b>'a t -&gt; 'a Seq.t -&gt; unit</b></p>
<p>Like <b>Dynarray.append_array</b> but with a sequence.</p>
<p>Warning: <b>append_seq a (to_seq_reentrant a)</b> simultaneously traverses <b>a</b> and adds element to it; the ordering of those operations is unspecified, and may result in an infinite loop -- the new elements may in turn be produced by <b>to_seq_reentrant a</b> and get added again and again.</p>

<p><i>val append_iter</i> : <b>'a t -&gt; (('a -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; unit</b></p>

<p><b>append_iter a iter x</b> adds each element of <b>x</b> to the end of <b>a</b> . This is <b>iter (add_last a) x</b> .</p>
<p>For example, <b>append_iter a List.iter [1;2;3]</b> would add elements <b>1</b> , <b>2</b> , and then <b>3</b> at the end of <b>a</b> . <b>append_iter a Queue.iter q</b> adds elements from the queue <b>q</b> .</p>

<p><i>val blit</i> : <b>src:'a t -&gt;</b> <b>src_pos:int -&gt; dst:'a t -&gt; dst_pos:int -&gt; len:int -&gt; unit</b></p>

<p><b>blit ~src ~src_pos ~dst ~dst_pos ~len</b> copies <b>len</b> elements from a source dynarray <b>src</b> , starting at index <b>src_pos</b> , to a destination dynarray <b>dst</b> , starting at index <b>dst_pos</b> . It works correctly even if <b>src</b> and <b>dst</b> are the same array, and the source and destination chunks overlap.</p>
<p>Unlike <b>Array.blit</b> , <b>Dynarray.blit</b> can extend the destination array with new elements: it is valid to call <b>blit</b> even when <b>dst_pos + len</b> is larger than <b>length dst</b> . The only requirement is that <b>dst_pos</b> must be at most <b>length dst</b> (included), so that there is no gap between the current elements and the blit region.</p>

<p><b>Raises Invalid_argument</b> if <b>src_pos</b> and <b>len</b> do not designate a valid subarray of <b>src</b> , or if <b>dst_pos</b> is strictly below <b>0</b> or strictly above <b>length dst</b> .</p>

 <h3>Removing elements</h3>
<p><i>val pop_last_opt</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>pop_last_opt a</b> removes and returns the last element of <b>a</b> , or <b>None</b> if the array is empty.</p>

<p><i>val pop_last</i> : <b>'a t -&gt; 'a</b></p>

<p><b>pop_last a</b> removes and returns the last element of <b>a</b> .</p>

<p><b>Raises Not_found</b> on an empty array.</p>

<p><i>val remove_last</i> : <b>'a t -&gt; unit</b></p>

<p><b>remove_last a</b> removes the last element of <b>a</b> , if any. It does nothing if <b>a</b> is empty.</p>

<p><i>val truncate</i> : <b>'a t -&gt; int -&gt; unit</b></p>

<p><b>truncate a n</b> truncates <b>a</b> to have at most <b>n</b> elements.</p>
<p>It removes elements whose index is greater or equal to <b>n</b> . It does nothing if <b>n &gt;= length a</b> .</p>

<p><b>truncate a n</b> is equivalent to:</p>
<pre>      if n &lt; 0 then invalid_argument &quot;...&quot;;
      while length a &gt; n do
        remove_last a
      done
    
</pre>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> .</p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><b>clear a</b> is <b>truncate a 0</b> , it removes all the elements of <b>a</b> .</p>

 <h3>Iteration</h3>
<p>The iteration functions traverse the elements of a dynamic array. Traversals of <b>a</b> are computed in increasing index order: from the element of index <b>0</b> to the element of index <b>length a - 1</b> .</p>
<p>It is a programming error to change the length of an array (by adding or removing elements) during an iteration on the array. Any iteration function will fail with <b>Invalid_argument</b> if it detects such a length change.</p>
<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iter f a</b> calls <b>f</b> on each element of <b>a</b> .</p>

<p><i>val iteri</i> : <b>(int -&gt; 'a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iteri f a</b> calls <b>f i x</b> for each <b>x</b> at index <b>i</b> in <b>a</b> .</p>

<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>map f a</b> is a new array of elements of the form <b>f x</b> for each element <b>x</b> of <b>a</b> .</p>
<p>For example, if the elements of <b>a</b> are <b>x0</b> , <b>x1</b> , <b>x2</b> , then the elements of <b>b</b> are <b>f x0</b> , <b>f x1</b> , <b>f x2</b> .</p>

<p><i>val mapi</i> : <b>(int -&gt; 'a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>mapi f a</b> is a new array of elements of the form <b>f i x</b> for each element <b>x</b> of <b>a</b> at index <b>i</b> .</p>
<p>For example, if the elements of <b>a</b> are <b>x0</b> , <b>x1</b> , <b>x2</b> , then the elements of <b>b</b> are <b>f 0 x0</b> , <b>f 1 x1</b> , <b>f 2 x2</b> .</p>

<p><i>val fold_left</i> : <b>('acc -&gt; 'a -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'acc</b></p>

<p><b>fold_left f acc a</b> folds <b>f</b> over <b>a</b> in order, starting with accumulator <b>acc</b> .</p>
<p>For example, if the elements of <b>a</b> are <b>x0</b> , <b>x1</b> , then <b>fold f acc a</b> is</p>
<pre>      let acc = f acc x0 in
      let acc = f acc x1 in
      acc
    
</pre>

<p><i>val fold_right</i> : <b>('a -&gt; 'acc -&gt; 'acc) -&gt; 'a t -&gt; 'acc -&gt; 'acc</b></p>

<p><b>fold_right f a acc</b> computes <b>f x0 (f x1 (... (f xn acc) ...))</b> where <b>x0</b> , <b>x1</b> , ..., <b>xn</b> are the elements of <b>a</b> .</p>

<p><i>val filter</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a t</b></p>

<p><b>filter f a</b> is a new array of all the elements of <b>a</b> that satisfy <b>f</b> . In other words, it is an array <b>b</b> such that, for each element <b>x</b> in <b>a</b> in order, <b>x</b> is added to <b>b</b> if <b>f x</b> is <b>true</b> .</p>
<p>For example, <b>filter (fun x -&gt; x &gt;= 0) a</b> is a new array of all non-negative elements of <b>a</b> , in order.</p>

<p><i>val filter_map</i> : <b>('a -&gt; 'b option) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>filter_map f a</b> is a new array of elements <b>y</b> such that <b>f x</b> is <b>Some y</b> for an element <b>x</b> of <b>a</b> . In others words, it is an array <b>b</b> such that, for each element <b>x</b> of <b>a</b> in order:</p>
<p>-if <b>f x = Some y</b> , then <b>y</b> is added to <b>b</b> ,</p>
<p>-if <b>f x = None</b> , then no element is added to <b>b</b> .</p>

<p>For example, <b>filter_map int_of_string_opt inputs</b> returns a new array of integers read from the strings in <b>inputs</b> , ignoring strings that cannot be converted to integers.</p>

 <h3>Dynarray scanning</h3>
<p><i>val exists</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>exists f a</b> is <b>true</b> if some element of <b>a</b> satisfies <b>f</b> .</p>
<p>For example, if the elements of <b>a</b> are <b>x0</b> , <b>x1</b> , <b>x2</b> , then <b>exists f a</b> is <b>f x0 || f x1 || f x2</b> .</p>

<p><i>val for_all</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>for_all f a</b> is <b>true</b> if all elements of <b>a</b> satisfy <b>f</b> . This includes the case where <b>a</b> is empty.</p>
<p>For example, if the elements of <b>a</b> are <b>x0</b> , <b>x1</b> , <b>x2</b> , then <b>for_all f a</b> is <b>f x0 &amp;&amp; f x1 &amp;&amp; f x2</b> .</p>

<p><i>val exists2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a t -&gt; 'b t -&gt; bool</b></p>
<p>Same as <b>Dynarray.exists</b> , but for a two-argument predicate.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> if the two arrays have different lengths.</p>

<p><i>val for_all2</i> : <b>('a -&gt; 'b -&gt; bool) -&gt; 'a t -&gt; 'b t -&gt; bool</b></p>
<p>Same as <b>Dynarray.for_all</b> , but for a two-argument predicate.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> if the two arrays have different lengths.</p>

<p><i>val mem</i> : <b>'a -&gt; 'a t -&gt; bool</b></p>

<p><b>mem a set</b> is true if and only if <b>a</b> is structurally equal to an element of <b>set</b> (i.e. there is an <b>x</b> in <b>set</b> such that <b>compare a x = 0</b> ).</p>

<p><b>Since</b> 5.3</p>

<p><i>val memq</i> : <b>'a -&gt; 'a t -&gt; bool</b></p>
<p>Same as <b>Dynarray.mem</b> , but uses physical equality instead of structural equality to compare array elements.</p>

<p><b>Since</b> 5.3</p>

<p><i>val find_opt</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; 'a option</b></p>

<p><b>find_opt f a</b> returns the first element of the array <b>a</b> that satisfies the predicate <b>f</b> , or <b>None</b> if there is no value that satisfies <b>f</b> in the array <b>a</b> .</p>

<p><b>Since</b> 5.3</p>

<p><i>val find_index</i> : <b>('a -&gt; bool) -&gt; 'a t -&gt; int option</b></p>

<p><b>find_index f a</b> returns <b>Some i</b> , where <b>i</b> is the index of the first element of the array <b>a</b> that satisfies <b>f x</b> , if there is such an element.</p>
<p>It returns <b>None</b> if there is no such element.</p>

<p><b>Since</b> 5.3</p>

<p><i>val find_map</i> : <b>('a -&gt; 'b option) -&gt; 'a t -&gt; 'b option</b></p>

<p><b>find_map f a</b> applies <b>f</b> to the elements of <b>a</b> in order, and returns the first result of the form <b>Some v</b> , or <b>None</b> if none exist.</p>

<p><b>Since</b> 5.3</p>

<p><i>val find_mapi</i> : <b>(int -&gt; 'a -&gt; 'b option) -&gt; 'a t -&gt; 'b option</b></p>
<p>Same as <b>find_map</b> , but the predicate is applied to the index of the element as first argument (counting from 0), and the element itself as second argument.</p>

<p><b>Since</b> 5.3</p>

 <h3>Comparison functions</h3>
<p>Comparison functions iterate over their arguments; it is a programming error to change their length during the iteration, see the <b>Dynarray.iteration</b> section above.</p>
<p><i>val equal</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; 'a t -&gt; bool</b></p>

<p><b>equal eq a b</b> holds when <b>a</b> and <b>b</b> have the same length, and for all indices <b>i</b> we have <b>eq (get a i) (get b i)</b> .</p>

<p><b>Since</b> 5.3</p>

<p><i>val compare</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a t -&gt; 'a t -&gt; int</b></p>

<p><b>compare cmp a b</b> compares <b>a</b> and <b>b</b> according to the shortlex order, that is, shorter arrays are smaller and equal-sized arrays are compared in lexicographic order using <b>cmp</b> to compare elements.</p>
<p>For more details on comparison functions, see <b>Array.sort</b> .</p>

<p><b>Since</b> 5.3</p>

 <h3>Conversions to other data structures</h3>
<p>Note: the <b>of_*</b> functions raise <b>Invalid_argument</b> if the length needs to grow beyond <b>Sys.max_array_length</b> .</p>
<p>The <b>to_*</b> functions, except those specifically marked &quot;reentrant&quot;, iterate on their dynarray argument. In particular it is a programming error if the length of the dynarray changes during their execution, and the conversion functions raise <b>Invalid_argument</b> if they observe such a change.</p>
<p><i>val of_array</i> : <b>'a array -&gt; 'a t</b></p>

<p><b>of_array arr</b> returns a dynamic array corresponding to the fixed-sized array <b>a</b> . Operates in <b>O(n)</b> time by making a copy.</p>

<p><i>val to_array</i> : <b>'a t -&gt; 'a array</b></p>

<p><b>to_array a</b> returns a fixed-sized array corresponding to the dynamic array <b>a</b> . This always allocate a new array and copies elements into it.</p>

<p><i>val of_list</i> : <b>'a list -&gt; 'a t</b></p>

<p><b>of_list l</b> is the array containing the elements of <b>l</b> in the same order.</p>

<p><i>val to_list</i> : <b>'a t -&gt; 'a list</b></p>

<p><b>to_list a</b> is a list with the elements contained in the array <b>a</b> .</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a t</b></p>

<p><b>of_seq seq</b> is an array containing the same elements as <b>seq</b> .</p>
<p>It traverses <b>seq</b> once and will terminate only if <b>seq</b> is finite.</p>

<p><i>val to_seq</i> : <b>'a t -&gt; 'a Seq.t</b></p>

<p><b>to_seq a</b> is the sequence of elements <b>get a 0</b> , <b>get a 1</b> ... <b>get a (length a - 1)</b> .</p>

<p><i>val to_seq_reentrant</i> : <b>'a t -&gt; 'a Seq.t</b></p>

<p><b>to_seq_reentrant a</b> is a reentrant variant of <b>Dynarray.to_seq</b> , in the sense that one may still access its elements after the length of <b>a</b> has changed.</p>
<p>Demanding the <b>i</b> -th element of the resulting sequence (which can happen zero, one or several times) will access the <b>i</b> -th element of <b>a</b> at the time of the demand. The sequence stops if <b>a</b> has less than <b>i</b> elements at this point.</p>

<p><i>val to_seq_rev</i> : <b>'a t -&gt; 'a Seq.t</b></p>

<p><b>to_seq_rev a</b> is the sequence of elements <b>get a (l - 1)</b> , <b>get a (l - 2)</b> ... <b>get a 0</b> , where <b>l</b> is <b>length a</b> at the time <b>to_seq_rev</b> is invoked.</p>

<p><i>val to_seq_rev_reentrant</i> : <b>'a t -&gt; 'a Seq.t</b></p>

<p><b>to_seq_rev_reentrant a</b> is a reentrant variant of <b>Dynarray.to_seq_rev</b> , in the sense that one may still access its elements after the length of <b>a</b> has changed.</p>
<p>Elements that have been removed from the array by the time they are demanded in the sequence are skipped.</p>

 <h3>Advanced topics for performance</h3> <h3>Backing array, capacity</h3>
<p>Internally, a dynamic array uses a backing array (a fixed-size array as provided by the <b>Array</b> module) whose length is greater or equal to the length of the dynamic array. We define the capacity of a dynamic array as the length of its backing array.</p>
<p>The capacity of a dynamic array is relevant in advanced scenarios, when reasoning about the performance of dynamic array programs:</p>
<p>-The memory usage of a dynamic array is proportional to its capacity, rather than its length.</p>
<p>-When there is no empty space left at the end of the backing array, adding elements requires allocating a new, larger backing array.</p>

<p>The implementation uses a standard exponential reallocation strategy which guarantees amortized constant-time operation; in particular, the total capacity of all backing arrays allocated over the lifetime of a dynamic array is at worst proportional to the total number of elements added.</p>
<p>In other words, users need not care about capacity and reallocations, and they will get reasonable behavior by default. However, in some performance-sensitive scenarios the functions below can help control memory usage or guarantee an optimal number of reallocations.</p>
<p><i>val capacity</i> : <b>'a t -&gt; int</b></p>

<p><b>capacity a</b> is the length of <b>a</b> 's backing array.</p>

<p><i>val ensure_capacity</i> : <b>'a t -&gt; int -&gt; unit</b></p>

<p><b>ensure_capacity a n</b> makes sure that the capacity of <b>a</b> is at least <b>n</b> .</p>

<p><b>Raises Invalid_argument</b> if the requested capacity is outside the range <b>0 .. Sys.max_array_length</b> .</p>
<p>An example would be to reimplement <b>Dynarray.of_array</b> without using <b>Dynarray.init</b> :</p>
<pre>    let of_array arr =
      let a = Dynarray.create () in
      Dynarray.ensure_capacity a (Array.length arr);
      Array.iter (fun v -&gt; add_last a v) arr
    
</pre>
<p>Using <b>ensure_capacity</b> guarantees that at most one reallocation will take place, instead of possibly several.</p>
<p>Without this <b>ensure_capacity</b> hint, the number of resizes would be logarithmic in the length of <b>arr</b> , creating a constant-factor slowdown noticeable when <b>arr</b> is large.</p>

<p><i>val ensure_extra_capacity</i> : <b>'a t -&gt; int -&gt; unit</b></p>

<p><b>ensure_extra_capacity a n</b> is <b>ensure_capacity a (length a + n)</b> , it makes sure that <b>a</b> has room for <b>n</b> extra items.</p>

<p><b>Raises Invalid_argument</b> if the total requested capacity is outside the range <b>0 .. Sys.max_array_length</b> .</p>
<p>A use case would be to implement <b>Dynarray.append_array</b> :</p>
<pre>    let append_array a arr =
      ensure_extra_capacity a (Array.length arr);
      Array.iter (fun v -&gt; add_last a v) arr
    
</pre>

<p><i>val fit_capacity</i> : <b>'a t -&gt; unit</b></p>

<p><b>fit_capacity a</b> reallocates a backing array if necessary, so that the resulting capacity is exactly <b>length a</b> , with no additional empty space at the end. This can be useful to make sure there is no memory wasted on a long-lived array.</p>
<p>Note that calling <b>fit_capacity</b> breaks the amortized complexity guarantees provided by the default reallocation strategy. Calling it repeatedly on an array may have quadratic complexity, both in time and in total number of words allocated.</p>
<p>If you know that a dynamic array has reached its final length, which will remain fixed in the future, it is sufficient to call <b>to_array</b> and only keep the resulting fixed-size array. <b>fit_capacity</b> is useful when you need to keep a dynamic array for eventual future resizes.</p>

<p><i>val set_capacity</i> : <b>'a t -&gt; int -&gt; unit</b></p>

<p><b>set_capacity a n</b> reallocates a backing array if necessary, so that the resulting capacity is exactly <b>n</b> . In particular, all elements of index <b>n</b> or greater are removed.</p>
<p>Like <b>Dynarray.fit_capacity</b> , this function breaks the amortized complexity guarantees provided by the reallocation strategy. Calling it repeatedly on an array may have quadratic complexity, both in time and in total number of words allocated.</p>
<p>This is an advanced function; in particular, <b>Dynarray.ensure_capacity</b> should be preferred to increase the capacity, as it preserves those amortized guarantees.</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b> .</p>

<p><i>val reset</i> : <b>'a t -&gt; unit</b></p>

<p><b>reset a</b> clears <b>a</b> and replaces its backing array by an empty array.</p>
<p>It is equivalent to <b>set_capacity a 0</b> or <b>clear a; fit_capacity a</b> .</p>

 <h3>No leaks: preservation of memory liveness</h3>
<p>The user-provided values reachable from a dynamic array <b>a</b> are exactly the elements in the indices <b>0</b> to <b>length a - 1</b> . In particular, no user-provided values are &quot;leaked&quot; by being present in the backing array at index <b>length a</b> or later.</p>
<p><i>val unsafe_to_iarray</i> : <b>capacity:int -&gt; ('a t -&gt; unit) -&gt; 'a iarray</b></p>

<p><b>unsafe_to_iarray ~capacity f</b> calls <b>f</b> on a new empty dynarray with the given <b>capacity</b> , then turns it into an immutable array without a copy, when possible, that is, if two conditions hold:</p>
<p>-the array elements are not floats, and</p>
<p>-after <b>f</b> returned, the array's capacity is equal to its length.</p>
<p>Note that the <b>capacity</b> argument is only a hint. For example, nothing prevents from calling <b>Dynarray.fit_capacity</b> at the end of <b>f</b> .</p>
<p>This function is unsafe because type safety may be broken by concurrent writes to the dynarray from other domains, without proper synchronization, before <b>f</b> returns.</p>

 <h3>Code examples</h3> <h3>Min-heaps for mutable priority queues</h3>
<p>We can use dynamic arrays to implement a mutable priority queue. A priority queue provides a function to add elements, and a function to extract the minimum element -- according to some comparison function.</p>

<pre>(* We present our priority queues as a functor
   parametrized on the comparison function. *)
module Heap (Elem : Map.OrderedType) : sig
  type t
  val create : unit -&gt; t
  val add : t -&gt; Elem.t -&gt; unit
  val pop_min : t -&gt; Elem.t option
end = struct

  (* Our priority queues are implemented using the standard &quot;min heap&quot;
     data structure, a dynamic array representing a binary tree. *)
  type t = Elem.t Dynarray.t
  let create = Dynarray.create

 (* The node of index [i] has as children the nodes of index [2 * i + 1]
    and [2 * i + 2] -- if they are valid indices in the dynarray. *)
  let left_child i = 2 * i + 1
  let right_child i = 2 * i + 2
  let parent_node i = (i - 1) / 2

  (* We use indexing operators for convenient notations. *)
  let ( .!() ) = Dynarray.get
  let ( .!()&lt;- ) = Dynarray.set

  (* Auxiliary functions to compare and swap two elements
     in the dynamic array. *)
  let order h i j =
    Elem.compare h.!(i) h.!(j)

  let swap h i j =
    let v = h.!(i) in
    h.!(i) &lt;- h.!(j);
    h.!(j) &lt;- v

  (* We say that a heap respects the &quot;heap ordering&quot; if the value of
     each node is smaller than the value of its children. The
     algorithm manipulates arrays that respect the heap algorithm,
     except for one node whose value may be too small or too large.

     The auxiliary functions [heap_up] and [heap_down] take
     such a misplaced value, and move it &quot;up&quot; (respectively: &quot;down&quot;)
     the tree by permuting it with its parent value (respectively:
     a child value) until the heap ordering is restored. *)

  let rec heap_up h i =
    if i = 0 then () else
    let parent = parent_node i in
    if order h i parent &lt; 0 then
      (swap h i parent; heap_up h parent)

  and heap_down h ~len i =
    let left, right = left_child i, right_child i in
    if left &gt;= len then () (* no child, stop *) else
    let smallest =
      if right &gt;= len then left (* no right child *) else
      if order h left right &lt; 0 then left else right
    in
    if order h i smallest &gt; 0 then
      (swap h i smallest; heap_down h ~len smallest)

  let add h s =
    let i = Dynarray.length h in
    Dynarray.add_last h s;
    heap_up h i

  let pop_min h =
    if Dynarray.is_empty h then None
    else begin
      (* Standard trick: swap the 'best' value at index 0
         with the last value of the array. *)
      let last = Dynarray.length h - 1 in
      swap h 0 last;
      (* At this point [pop_last] returns the 'best' value,
         and leaves a heap with one misplaced element at index [0]. *)
      let best = Dynarray.pop_last h in
      (* Restore the heap ordering -- does nothing if the heap is empty. *)
      heap_down h ~len:last 0;
      Some best
    end
end
</pre>
<p>The production code from which this example was inspired includes logic to free the backing array when the heap becomes empty, only in the case where the capacity is above a certain threshold. This can be done by calling the following function from <b>pop</b> :</p>

<pre>let shrink h =
  if Dynarray.length h = 0 &amp;&amp; Dynarray.capacity h &gt; 1 lsl 18 then
    Dynarray.reset h
</pre>
<p>The <b>Heap</b> functor can be used to implement a sorting function, by adding all elements into a priority queue and then extracting them in order.</p>

<pre>let heap_sort (type a) cmp li =
  let module Heap = Heap(struct type t = a let compare = cmp end) in
  let heap = Heap.create () in
  List.iter (Heap.add heap) li;
  List.map (fun _ -&gt; Heap.pop_min heap |&gt; Option.get) li
</pre>
