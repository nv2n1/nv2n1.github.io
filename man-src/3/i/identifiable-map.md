---
title: "Identifiable.Map(3)"
name: "identifiable-map"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-map/"
description: "Identifiable.Map – no description"
---

<p>Identifiable.Map – no description</p> <h2>Module type</h2>
<p>Module type Identifiable.Map</p> <h2>Documentation</h2>
<p>Module type <b>Map</b> <br/> = <b>sig end</b></p>

<p><i>module T :</i> <b>Map.OrderedType</b></p>

<p><i>include Map.S</i></p>

<p><i>val of_list</i> : <b>(key * 'a) list -&gt; 'a t</b></p>

<p><i>val disjoint_union</i> : <b>?eq:('a -&gt; 'a -&gt; bool) -&gt;</b> <b>?print:(Format.formatter -&gt; 'a -&gt; unit) -&gt; 'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>disjoint_union m1 m2</b> contains all bindings from <b>m1</b> and <b>m2</b> . If some binding is present in both and the associated value is not equal, a Fatal_error is raised</p>

<p><i>val union_right</i> : <b>'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>union_right m1 m2</b> contains all bindings from <b>m1</b> and <b>m2</b> . If some binding is present in both, the one from <b>m2</b> is taken</p>

<p><i>val union_left</i> : <b>'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><b>union_left m1 m2 = union_right m2 m1</b></p>

<p><i>val union_merge</i> : <b>('a -&gt; 'a -&gt; 'a) -&gt; 'a t -&gt; 'a t -&gt; 'a t</b></p>

<p><i>val rename</i> : <b>key t -&gt; key -&gt; key</b></p>

<p><i>val map_keys</i> : <b>(key -&gt; key) -&gt; 'a t -&gt; 'a t</b></p>

<p><i>val keys</i> : <b>'a t -&gt; Stdlib.Set.Make(T).t</b></p>

<p><i>val data</i> : <b>'a t -&gt; 'a list</b></p>

<p><i>val of_set</i> : <b>(key -&gt; 'a) -&gt; Stdlib.Set.Make(T).t -&gt; 'a t</b></p>

<p><i>val transpose_keys_and_data</i> : <b>key t -&gt; key t</b></p>

<p><i>val transpose_keys_and_data_set</i> : <b>key t -&gt; Stdlib.Set.Make(T).t t</b></p>

<p><i>val print</i> : <b>(Format.formatter -&gt; 'a -&gt; unit) -&gt;</b> <b>Format.formatter -&gt; 'a t -&gt; unit</b></p>
