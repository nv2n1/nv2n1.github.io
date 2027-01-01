---
title: "MoreLabels.Hashtbl.SeededS(3)"
name: "morelabels-hashtbl-seededs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-hashtbl-seededs/"
description: "MoreLabels.Hashtbl.SeededS – The output signature of the functor MoreLabels.Hashtbl.MakeSeeded."
---

<p>MoreLabels.Hashtbl.SeededS – The output signature of the functor MoreLabels.Hashtbl.MakeSeeded.</p> <h2>Module type</h2>
<p>Module type MoreLabels.Hashtbl.SeededS</p> <h2>Documentation</h2>
<p>Module type <b>SeededS</b> <br/> = <b>sig end</b></p>

<p>The output signature of the functor <b>MoreLabels.Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>type key</i></p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p><i>val create</i> : <b>?random:bool -&gt; int -&gt; 'a t</b></p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><i>val reset</i> : <b>'a t -&gt; unit</b></p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><i>val add</i> : <b>'a t -&gt;</b> <b>key:key -&gt; data:'a -&gt; unit</b></p>

<p><i>val remove</i> : <b>'a t -&gt; key -&gt; unit</b></p>

<p><i>val find</i> : <b>'a t -&gt; key -&gt; 'a</b></p>

<p><i>val find_opt</i> : <b>'a t -&gt;</b> <b>key -&gt; 'a option</b></p>
<p><b>Since</b> 4.05</p>

<p><i>val find_all</i> : <b>'a t -&gt; key -&gt; 'a list</b></p>

<p><i>val replace</i> : <b>'a t -&gt;</b> <b>key:key -&gt; data:'a -&gt; unit</b></p>

<p><i>val mem</i> : <b>'a t -&gt; key -&gt; bool</b></p>

<p><i>val iter</i> : <b>f:(key:key -&gt; data:'a -&gt; unit) -&gt;</b> <b>'a t -&gt; unit</b></p>

<p><i>val filter_map_inplace</i> : <b>f:(key:key -&gt; data:'a -&gt; 'a option) -&gt;</b> <b>'a t -&gt; unit</b></p>
<p><b>Since</b> 4.03</p>

<p><i>val fold</i> : <b>f:(key:key -&gt; data:'a -&gt; 'acc -&gt; 'acc) -&gt;</b> <b>'a t -&gt; init:'acc -&gt; 'acc</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val stats</i> : <b>'a t -&gt; MoreLabels.Hashtbl.statistics</b></p>

<p><i>val to_seq</i> : <b>'a t -&gt;</b> <b>(key * 'a) Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val to_seq_keys</i> : <b>'a t -&gt;</b> <b>key Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val to_seq_values</i> : <b>'a t -&gt; 'a Seq.t</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>'a t -&gt;</b> <b>(key * 'a) Seq.t -&gt; unit</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val replace_seq</i> : <b>'a t -&gt;</b> <b>(key * 'a) Seq.t -&gt; unit</b></p>
<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>(key * 'a) Seq.t -&gt;</b> <b>'a t</b></p>
<p><b>Since</b> 4.07</p>
