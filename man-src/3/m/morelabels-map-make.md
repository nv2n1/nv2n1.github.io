---
title: "MoreLabels.Map.Make(3)"
name: "morelabels-map-make"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-map-make/"
description: "MoreLabels.Map.Make – Functor building an implementation of the map structure given a totally ordered type."
---

<p>MoreLabels.Map.Make – Functor building an implementation of the map structure given a totally ordered type.</p> <h2>Module</h2>
<p>Module MoreLabels.Map.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the map structure given a totally ordered type.</p>

<p><b>Parameters:</b></p>
<p>&quot;Ord&quot;</p>
<p><b>MoreLabels.Map.OrderedType</b></p>

 <h3>Maps</h3>
<p><i>type key</i></p>

<p>The type of the map keys.</p>

<p><i>type</i> <b>!+'a</b> <i>t</i></p>

<p>The type of maps from type <b>key</b> to type <b>'a</b> .</p>

<p><i>val empty</i> : <b>'a t</b></p>
<p>The empty map.</p>

<p><i>val add</i> : <b>key:key -&gt;</b> <b>data:'a -&gt; 'a t -&gt; 'a t</b></p>

<p><b>add ~key ~data m</b> returns a map containing the same bindings as <b>m</b> , plus a binding of <b>key</b> to <b>data</b> . If <b>key</b> was already bound in <b>m</b> to a value that is physically equal to <b>data</b> , <b>m</b> is returned unchanged (the result of the function is then physically equal to <b>m</b> ). Otherwise, the previous binding of <b>key</b> in <b>m</b> disappears.</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><i>val add_to_list</i> : <b>key:key -&gt;</b> <b>data:'a -&gt; 'a list t -&gt; 'a list t</b></p>

<p><b>add_to_list ~key ~data m</b> is <b>m</b> with <b>key</b> mapped to <b>l</b> such that <b>l</b> is <b>data :: Map.find key m</b> if <b>key</b> was bound in <b>m</b> and <b>[data]</b> otherwise.</p>

<p><b>Since</b> 5.1</p>

<p><i>val update</i> : <b>key:key -&gt;</b> <b>f:('a option -&gt; 'a option) -&gt; 'a t -&gt; 'a t</b></p>

<p><b>update ~key ~f m</b> returns a map containing the same bindings as <b>m</b> , except for the binding of <b>key</b> . Depending on the value of <b>y</b> where <b>y</b> is <b>f (find_opt key m)</b> , the binding of <b>key</b> is added, removed or updated. If <b>y</b> is <b>None</b> , the binding is removed if it exists; otherwise, if <b>y</b> is <b>Some z</b> then <b>key</b> is associated to <b>z</b> in the resulting map. If <b>key</b> was already bound in <b>m</b> to a value that is physically equal to <b>z</b> , <b>m</b> is returned unchanged (the result of the function is then physically equal to <b>m</b> ).</p>

<p><b>Since</b> 4.06</p>

<p><i>val singleton</i> : <b>key -&gt; 'a -&gt; 'a t</b></p>

<p><b>singleton x y</b> returns the one-element map that contains a binding <b>y</b> for <b>x</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val remove</i> : <b>key -&gt; 'a t -&gt; 'a t</b></p>

<p><b>remove x m</b> returns a map containing the same bindings as <b>m</b> , except for <b>x</b> which is unbound in the returned map. If <b>x</b> was not in <b>m</b> , <b>m</b> is returned unchanged (the result of the function is then physically equal to <b>m</b> ).</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><i>val merge</i> : <b>f:(key -&gt; 'a option -&gt; 'b option -&gt; 'c option) -&gt;</b> <b>'a t -&gt; 'b t -&gt; 'c t</b></p>

<p><b>merge ~f m1 m2</b> computes a map whose keys are a subset of the keys of <b>m1</b> and of <b>m2</b> . The presence of each such binding, and the corresponding value, is determined with the function <b>f</b> . In terms of the <b>find_opt</b> operation, we have <b>find_opt x (merge f m1 m2) = f x (find_opt x m1) (find_opt x m2)</b> for any key <b>x</b> , provided that <b>f x None None = None</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val union</i> : <b>f:(key -&gt; 'a -&gt; 'a -&gt; 'a option) -&gt;</b> <b>'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>union ~f m1 m2</b> computes a map whose keys are a subset of the keys of <b>m1</b> and of <b>m2</b> . When the same binding is defined in both arguments, the function <b>f</b> is used to combine them. This is a special case of <b>merge</b> : <b>union f m1 m2</b> is equivalent to <b>merge f' m1 m2</b> , where</p>
<p>- <b>f' _key None None = None</b></p>

<p>- <b>f' _key (Some v) None = Some v</b></p>

<p>- <b>f' _key None (Some v) = Some v</b></p>

<p>- <b>f' key (Some v1) (Some v2) = f key v1 v2</b></p>

<p><b>Since</b> 4.03</p>

<p><i>val cardinal</i> : <b>'a t -&gt; int</b></p>
<p>Return the number of bindings of a map.</p>

<p><b>Since</b> 3.12</p>

 <h3>Bindings</h3>
<p><i>val bindings</i> : <b>'a t -&gt; (key * 'a) list</b></p>
<p>Return the list of all bindings of the given map. The returned list is sorted in increasing order of keys with respect to the ordering <b>Ord.compare</b> , where <b>Ord</b> is the argument given to <b>MoreLabels.Map.Make</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val min_binding</i> : <b>'a t -&gt; key * 'a</b></p>
<p>Return the binding with the smallest key in a given map (with respect to the <b>Ord.compare</b> ordering), or raise <b>Not_found</b> if the map is empty.</p>

<p><b>Since</b> 3.12</p>

<p><i>val min_binding_opt</i> : <b>'a t -&gt; (key * 'a) option</b></p>
<p>Return the binding with the smallest key in the given map (with respect to the <b>Ord.compare</b> ordering), or <b>None</b> if the map is empty.</p>

<p><b>Since</b> 4.05</p>

<p><i>val max_binding</i> : <b>'a t -&gt; key * 'a</b></p>
<p>Same as <b>MoreLabels.Map.S.min_binding</b> , but returns the binding with the largest key in the given map.</p>

<p><b>Since</b> 3.12</p>

<p><i>val max_binding_opt</i> : <b>'a t -&gt; (key * 'a) option</b></p>
<p>Same as <b>MoreLabels.Map.S.min_binding_opt</b> , but returns the binding with the largest key in the given map.</p>

<p><b>Since</b> 4.05</p>

<p><i>val choose</i> : <b>'a t -&gt; key * 'a</b></p>
<p>Return one binding of the given map, or raise <b>Not_found</b> if the map is empty. Which binding is chosen is unspecified, but equal bindings will be chosen for equal maps.</p>

<p><b>Since</b> 3.12</p>

<p><i>val choose_opt</i> : <b>'a t -&gt; (key * 'a) option</b></p>
<p>Return one binding of the given map, or <b>None</b> if the map is empty. Which binding is chosen is unspecified, but equal bindings will be chosen for equal maps.</p>

<p><b>Since</b> 4.05</p>

 <h3>Searching</h3>
<p><i>val find</i> : <b>key -&gt; 'a t -&gt; 'a</b></p>

<p><b>find x m</b> returns the current value of <b>x</b> in <b>m</b> , or raises <b>Not_found</b> if no binding for <b>x</b> exists.</p>

<p><i>val find_opt</i> : <b>key -&gt; 'a t -&gt; 'a option</b></p>

<p><b>find_opt x m</b> returns <b>Some v</b> if the current value of <b>x</b> in <b>m</b> is <b>v</b> , or <b>None</b> if no binding for <b>x</b> exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_first</i> : <b>f:(key -&gt; bool) -&gt;</b> <b>'a t -&gt; key * 'a</b></p>

<p><b>find_first ~f m</b> , where <b>f</b> is a monotonically increasing function, returns the binding of <b>m</b> with the lowest key <b>k</b> such that <b>f k</b> , or raises <b>Not_found</b> if no such key exists.</p>
<p>For example, <b>find_first (fun k -&gt; Ord.compare k x &gt;= 0) m</b> will return the first binding <b>k, v</b> of <b>m</b> where <b>Ord.compare k x &gt;= 0</b> (intuitively: <b>k &gt;= x</b> ), or raise <b>Not_found</b> if <b>x</b> is greater than any element of <b>m</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_first_opt</i> : <b>f:(key -&gt; bool) -&gt;</b> <b>'a t -&gt; (key * 'a) option</b></p>

<p><b>find_first_opt ~f m</b> , where <b>f</b> is a monotonically increasing function, returns an option containing the binding of <b>m</b> with the lowest key <b>k</b> such that <b>f k</b> , or <b>None</b> if no such key exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_last</i> : <b>f:(key -&gt; bool) -&gt;</b> <b>'a t -&gt; key * 'a</b></p>

<p><b>find_last ~f m</b> , where <b>f</b> is a monotonically decreasing function, returns the binding of <b>m</b> with the highest key <b>k</b> such that <b>f k</b> , or raises <b>Not_found</b> if no such key exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_last_opt</i> : <b>f:(key -&gt; bool) -&gt;</b> <b>'a t -&gt; (key * 'a) option</b></p>

<p><b>find_last_opt ~f m</b> , where <b>f</b> is a monotonically decreasing function, returns an option containing the binding of <b>m</b> with the highest key <b>k</b> such that <b>f k</b> , or <b>None</b> if no such key exists.</p>

<p><b>Since</b> 4.05</p>

 <h3>Traversing</h3>
<p><i>val iter</i> : <b>f:(key:key -&gt; data:'a -&gt; unit) -&gt;</b> <b>'a t -&gt; unit</b></p>

<p><b>iter ~f m</b> applies <b>f</b> to all bindings in map <b>m</b> . <b>f</b> receives the key as first argument, and the associated value as second argument. The bindings are passed to <b>f</b> in increasing order with respect to the ordering over the type of the keys.</p>

<p><i>val fold</i> : <b>f:(key:key -&gt; data:'a -&gt; 'acc -&gt; 'acc) -&gt;</b> <b>'a t -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>fold ~f m ~init</b> computes <b>(f kN dN ... (f k1 d1 init)...)</b> , where <b>k1 ... kN</b> are the keys of all bindings in <b>m</b> (in increasing order), and <b>d1 ... dN</b> are the associated data.</p>

 <h3>Transforming</h3>
<p><i>val map</i> : <b>f:('a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>map ~f m</b> returns a map with same domain as <b>m</b> , where the associated value <b>a</b> of all bindings of <b>m</b> has been replaced by the result of the application of <b>f</b> to <b>a</b> . The bindings are passed to <b>f</b> in increasing order with respect to the ordering over the type of the keys.</p>

<p><i>val mapi</i> : <b>f:(key -&gt; 'a -&gt; 'b) -&gt;</b> <b>'a t -&gt; 'b t</b></p>
<p>Same as <b>MoreLabels.Map.S.map</b> , but the function receives as arguments both the key and the associated value for each binding of the map.</p>

<p><i>val filter</i> : <b>f:(key -&gt; 'a -&gt; bool) -&gt;</b> <b>'a t -&gt; 'a t</b></p>

<p><b>filter ~f m</b> returns the map with all the bindings in <b>m</b> that satisfy predicate <b>p</b> . If every binding in <b>m</b> satisfies <b>f</b> , <b>m</b> is returned unchanged (the result of the function is then physically equal to <b>m</b> )</p>

<p><b>Before4.03</b> Physical equality was not ensured.</p>

<p><b>Since</b> 3.12</p>

<p><i>val filter_map</i> : <b>f:(key -&gt; 'a -&gt; 'b option) -&gt;</b> <b>'a t -&gt; 'b t</b></p>

<p><b>filter_map ~f m</b> applies the function <b>f</b> to every binding of <b>m</b> , and builds a map from the results. For each binding <b>(k, v)</b> in the input map:</p>
<p>-if <b>f k v</b> is <b>None</b> then <b>k</b> is not in the result,</p>
<p>-if <b>f k v</b> is <b>Some v'</b> then the binding <b>(k, v')</b> is in the output map.</p>
<p>For example, the following function on maps whose values are lists</p>
<pre>          filter_map
            (fun _k li -&gt; match li with [] -&gt; None | _::tl -&gt; Some tl)
            m
          
</pre><p>drops all bindings of <b>m</b> whose value is an empty list, and pops the first element of each value that is non-empty.</p>
<p><b>Since</b> 4.11</p>

<p><i>val partition</i> : <b>f:(key -&gt; 'a -&gt; bool) -&gt;</b> <b>'a t -&gt; 'a t * 'a t</b></p>

<p><b>partition ~f m</b> returns a pair of maps <b>(m1, m2)</b> , where <b>m1</b> contains all the bindings of <b>m</b> that satisfy the predicate <b>f</b> , and <b>m2</b> is the map with all the bindings of <b>m</b> that do not satisfy <b>f</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val split</i> : <b>key -&gt;</b> <b>'a t -&gt;</b> <b>'a t * 'a option * 'a t</b></p>

<p><b>split x m</b> returns a triple <b>(l, data, r)</b> , where <b>l</b> is the map with all the bindings of <b>m</b> whose key is strictly less than <b>x</b> ; <b>r</b> is the map with all the bindings of <b>m</b> whose key is strictly greater than <b>x</b> ; <b>data</b> is <b>None</b> if <b>m</b> contains no binding for <b>x</b> , or <b>Some v</b> if <b>m</b> binds <b>v</b> to <b>x</b> .</p>

<p><b>Since</b> 3.12</p>

 <h3>Predicates and comparisons</h3>
<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>
<p>Test whether a map is empty or not.</p>

<p><i>val mem</i> : <b>key -&gt; 'a t -&gt; bool</b></p>

<p><b>mem x m</b> returns <b>true</b> if <b>m</b> contains a binding for <b>x</b> , and <b>false</b> otherwise.</p>

<p><i>val equal</i> : <b>cmp:('a -&gt; 'a -&gt; bool) -&gt;</b> <b>'a t -&gt; 'a t -&gt; bool</b></p>

<p><b>equal ~cmp m1 m2</b> tests whether the maps <b>m1</b> and <b>m2</b> are equal, that is, contain equal keys and associate them with equal data. <b>cmp</b> is the equality predicate used to compare the data associated with the keys.</p>

<p><i>val compare</i> : <b>cmp:('a -&gt; 'a -&gt; int) -&gt;</b> <b>'a t -&gt; 'a t -&gt; int</b></p>
<p>Total ordering between maps. The first argument is a total ordering used to compare data associated with equal keys in the two maps.</p>

<p><i>val for_all</i> : <b>f:(key -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>for_all ~f m</b> checks if all the bindings of the map satisfy the predicate <b>f</b> .</p>

<p><b>Since</b> 3.12</p>

<p><i>val exists</i> : <b>f:(key -&gt; 'a -&gt; bool) -&gt; 'a t -&gt; bool</b></p>

<p><b>exists ~f m</b> checks if at least one binding of the map satisfies the predicate <b>f</b> .</p>

<p><b>Since</b> 3.12</p>

 <h3>Converting</h3>
<p><i>val to_list</i> : <b>'a t -&gt; (key * 'a) list</b></p>

<p><b>to_list m</b> is <b>MoreLabels.Map.S.bindings</b> <b>m</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val of_list</i> : <b>(key * 'a) list -&gt; 'a t</b></p>

<p><b>of_list bs</b> adds the bindings of <b>bs</b> to the empty map, in list order (if a key is bound twice in <b>bs</b> the last one takes over).</p>

<p><b>Since</b> 5.1</p>

<p><i>val to_seq</i> : <b>'a t -&gt; (key * 'a) Seq.t</b></p>
<p>Iterate on the whole map, in ascending order of keys</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_rev_seq</i> : <b>'a t -&gt; (key * 'a) Seq.t</b></p>
<p>Iterate on the whole map, in descending order of keys</p>

<p><b>Since</b> 4.12</p>

<p><i>val to_seq_from</i> : <b>key -&gt;</b> <b>'a t -&gt; (key * 'a) Seq.t</b></p>

<p><b>to_seq_from k m</b> iterates on a subset of the bindings of <b>m</b> , in ascending order of keys, from key <b>k</b> or above.</p>

<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>(key * 'a) Seq.t -&gt;</b> <b>'a t -&gt; 'a t</b></p>
<p>Add the given bindings to the map, in order.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>(key * 'a) Seq.t -&gt; 'a t</b></p>
<p>Build a map from the given bindings</p>

<p><b>Since</b> 4.07</p>
