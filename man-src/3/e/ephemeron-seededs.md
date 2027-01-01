---
title: "Ephemeron.SeededS(3)"
name: "ephemeron-seededs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-seededs/"
description: "Ephemeron.SeededS – The output signature of the functors Ephemeron.K1.MakeSeeded and Ephemeron.K2.MakeSeeded."
---

<p>Ephemeron.SeededS – The output signature of the functors Ephemeron.K1.MakeSeeded and Ephemeron.K2.MakeSeeded.</p> <h2>Module type</h2>
<p>Module type Ephemeron.SeededS</p> <h2>Documentation</h2>
<p>Module type <b>SeededS</b> <br/> = <b>sig end</b></p>

<p>The output signature of the functors <b>Ephemeron.K1.MakeSeeded</b> and <b>Ephemeron.K2.MakeSeeded</b> .</p>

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
