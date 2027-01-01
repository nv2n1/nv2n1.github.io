---
title: "MoreLabels.Hashtbl.Make(3)"
name: "morelabels-hashtbl-make"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-hashtbl-make/"
description: "MoreLabels.Hashtbl.Make – Functor building an implementation of the hashtable structure."
---

<p>MoreLabels.Hashtbl.Make – Functor building an implementation of the hashtable structure.</p> <h2>Module</h2>
<p>Module MoreLabels.Hashtbl.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(H : HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the hashtable structure. The functor <b>Hashtbl.Make</b> returns a structure containing a type <b>key</b> of keys and a type <b>'a t</b> of hash tables associating data of type <b>'a</b> to keys of type <b>key</b> . The operations perform similarly to those of the generic interface, but use the hashing and equality functions specified in the functor argument <b>H</b> instead of generic equality and hashing. Since the hash function is not seeded, the <b>create</b> operation of the result structure always returns non-randomized hash tables.</p>

<p><b>Parameters:</b></p>
<p>&quot;H&quot;</p>
<p><b>MoreLabels.Hashtbl.HashedType</b></p>

<p><i>type key</i></p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p><i>val create</i> : <b>int -&gt; 'a t</b></p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><i>val reset</i> : <b>'a t -&gt; unit</b></p>
<p><b>Since</b> 4.00</p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><i>val add</i> : <b>'a t -&gt; key:key -&gt; data:'a -&gt; unit</b></p>

<p><i>val remove</i> : <b>'a t -&gt; key -&gt; unit</b></p>

<p><i>val find</i> : <b>'a t -&gt; key -&gt; 'a</b></p>

<p><i>val find_opt</i> : <b>'a t -&gt; key -&gt; 'a option</b></p>
<p><b>Since</b> 4.05</p>

<p><i>val find_all</i> : <b>'a t -&gt; key -&gt; 'a list</b></p>

<p><i>val replace</i> : <b>'a t -&gt; key:key -&gt; data:'a -&gt; unit</b></p>

<p><i>val mem</i> : <b>'a t -&gt; key -&gt; bool</b></p>

<p><i>val iter</i> : <b>f:(key:key -&gt; data:'a -&gt; unit) -&gt;</b> <b>'a t -&gt; unit</b></p>

<p><i>val filter_map_inplace</i> : <b>f:(key:key -&gt; data:'a -&gt; 'a option) -&gt;</b> <b>'a t -&gt; unit</b></p>
<p><b>Since</b> 4.03</p>

<p><i>val fold</i> : <b>f:(key:key -&gt; data:'a -&gt; 'acc -&gt; 'acc) -&gt;</b> <b>'a t -&gt; init:'acc -&gt; 'acc</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val stats</i> : <b>'a t -&gt; MoreLabels.Hashtbl.statistics</b></p>
<p><b>Since</b> 4.00</p>

<p><i>val to_seq</i> : <b>'a t -&gt; (key * 'a) Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val to_seq_keys</i> : <b>'a t -&gt; key Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val to_seq_values</i> : <b>'a t -&gt; 'a Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>'a t -&gt;</b> <b>(key * 'a) Seq.t -&gt; unit</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val replace_seq</i> : <b>'a t -&gt;</b> <b>(key * 'a) Seq.t -&gt; unit</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>(key * 'a) Seq.t -&gt; 'a t</b></p>
<p><b>Since</b> 4.07</p>
