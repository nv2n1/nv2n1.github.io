---
title: "Ephemeron.K2.MakeSeeded(3)"
name: "ephemeron-k2-makeseeded"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-k2-makeseeded/"
description: "Ephemeron.K2.MakeSeeded – Functor building an implementation of a weak hash table."
---

<p>Ephemeron.K2.MakeSeeded – Functor building an implementation of a weak hash table.</p> <h2>Module</h2>
<p>Module Ephemeron.K2.MakeSeeded</p> <h2>Documentation</h2>
<p>Module <b>MakeSeeded</b> <br/> : <b>(H1 : Hashtbl.SeededHashedType) (H2 : Hashtbl.SeededHashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table. The seed is similar to the one of <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Parameters:</b></p>
<p>&quot;H1&quot;</p>
<p><b>Stdlib.Hashtbl.SeededHashedType</b></p>

<p>&quot;H2&quot;</p>
<p><b>Stdlib.Hashtbl.SeededHashedType</b></p>

<p><i>type key</i></p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p><i>val create</i> : <b>?random:bool -&gt; int -&gt; 'a t</b></p>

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
