---
title: "Atomic.Loc(3)"
name: "atomic-loc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atomic-loc/"
description: "Atomic.Loc – Atomic \"locations\", such as record fields."
---

<p>Atomic.Loc – Atomic &quot;locations&quot;, such as record fields.</p> <h2>Module</h2>
<p>Module Atomic.Loc</p> <h2>Documentation</h2>
<p>Module <b>Loc</b> <br/> : <b>sig end</b></p>

<p>Atomic &quot;locations&quot;, such as record fields.</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a atomic_loc</b></p>

<p>This module exposes a dedicated type <b>'a Atomic.Loc.t</b> for atomic locations (storing a value of type <b>'a</b> ) inside objects that may not be atomic references. It is used in particular for atomic record fields: if a record <b>r</b> has an atomic field <b>f</b> of type <b>foo</b> , then <b>[%atomic.loc r.f]</b> has type <b>foo Atomic.Loc.t</b> .</p>
<p>The API below mirrors the API to access <b>Atomic.Loc.t</b> , see the documentation above for more information.</p>

<p><i>val get</i> : <b>'a t -&gt; 'a</b></p>

<p><i>val set</i> : <b>'a t -&gt; 'a -&gt; unit</b></p>

<p><i>val exchange</i> : <b>'a t -&gt; 'a -&gt; 'a</b></p>

<p><i>val compare_and_set</i> : <b>'a t -&gt; 'a -&gt; 'a -&gt; bool</b></p>

<p><i>val fetch_and_add</i> : <b>int t -&gt; int -&gt; int</b></p>

<p><i>val incr</i> : <b>int t -&gt; unit</b></p>

<p><i>val decr</i> : <b>int t -&gt; unit</b></p>
