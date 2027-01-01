---
title: "Ephemeron.K2.Make(3)"
name: "ephemeron-k2-make"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-k2-make/"
description: "Ephemeron.K2.Make – Functor building an implementation of a weak hash table"
---

<p>Ephemeron.K2.Make – Functor building an implementation of a weak hash table</p> <h2>Module</h2>
<p>Module Ephemeron.K2.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(H1 : Hashtbl.HashedType) (H2 : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table</p>

<p><b>Parameters:</b></p>
<p>&quot;H1&quot;</p>
<p><b>Stdlib.Hashtbl.HashedType</b></p>

<p>&quot;H2&quot;</p>
<p><b>Stdlib.Hashtbl.HashedType</b></p>

<p>Propose the same interface as usual hash table. However since the bindings are weak, even if <b>mem h k</b> is true, a subsequent <b>find h k</b> may raise <b>Not_found</b> because the garbage collector can run between the two.</p>
<p><i>type key</i></p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p><i>val create</i> : <b>int -&gt; 'a t</b></p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><i>val reset</i> : <b>'a t -&gt; unit</b></p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><i>val add</i> : <b>'a t -&gt; key -&gt; 'a -&gt; unit</b></p>

<p><i>val remove</i> : <b>'a t -&gt; key -&gt; unit</b></p>

<p><i>val find</i> : <b>'a t -&gt; key -&gt; 'a</b></p>

<p><i>val find_opt</i> : <b>'a t -&gt; key -&gt; 'a option</b></p>

<p><i>val find_all</i> : <b>'a t -&gt; key -&gt; 'a list</b></p>

<p><i>val replace</i> : <b>'a t -&gt; key -&gt; 'a -&gt; unit</b></p>

<p><i>val mem</i> : <b>'a t -&gt; key -&gt; bool</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val stats</i> : <b>'a t -&gt; Hashtbl.statistics</b></p>

<p><i>val add_seq</i> : <b>'a t -&gt; (key * 'a) Seq.t -&gt; unit</b></p>

<p><i>val replace_seq</i> : <b>'a t -&gt; (key * 'a) Seq.t -&gt; unit</b></p>

<p><i>val of_seq</i> : <b>(key * 'a) Seq.t -&gt; 'a t</b></p>

<p><i>val clean</i> : <b>'a t -&gt; unit</b></p>
<p>remove all dead bindings. Done automatically during automatic resizing.</p>

<p><i>val stats_alive</i> : <b>'a t -&gt; Hashtbl.statistics</b></p>
<p>same as <b>Hashtbl.SeededS.stats</b> but only count the alive bindings</p>
