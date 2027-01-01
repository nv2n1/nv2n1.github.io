---
title: "Identifiable.Tbl(3)"
name: "identifiable-tbl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-tbl/"
description: "Identifiable.Tbl – no description"
---

<p>Identifiable.Tbl – no description</p> <h2>Module type</h2>
<p>Module type Identifiable.Tbl</p> <h2>Documentation</h2>
<p>Module type <b>Tbl</b> <br/> = <b>sig end</b></p>

<p><i>module T :</i> <b>sig end</b></p>

<p><i>include Hashtbl.S</i></p>

<p><i>val to_list</i> : <b>'a t -&gt; (T.t * 'a) list</b></p>

<p><i>val of_list</i> : <b>(T.t * 'a) list -&gt; 'a t</b></p>

<p><i>val to_map</i> : <b>'a t -&gt; 'a Stdlib.Map.Make(T).t</b></p>

<p><i>val of_map</i> : <b>'a Stdlib.Map.Make(T).t -&gt; 'a t</b></p>

<p><i>val memoize</i> : <b>'a t -&gt; (key -&gt; 'a) -&gt; key -&gt; 'a</b></p>

<p><i>val map</i> : <b>'a t -&gt; ('a -&gt; 'b) -&gt; 'b t</b></p>
