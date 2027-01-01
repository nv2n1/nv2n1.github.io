---
title: "MoreLabels.Hashtbl.SeededHashedType(3)"
name: "morelabels-hashtbl-seededhashedtype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-hashtbl-seededhashedtype/"
description: "MoreLabels.Hashtbl.SeededHashedType – The input signature of the functor MoreLabels.Hashtbl.MakeSeeded."
---

<p>MoreLabels.Hashtbl.SeededHashedType – The input signature of the functor MoreLabels.Hashtbl.MakeSeeded.</p> <h2>Module type</h2>
<p>Module type MoreLabels.Hashtbl.SeededHashedType</p> <h2>Documentation</h2>
<p>Module type <b>SeededHashedType</b> <br/> = <b>sig end</b></p>

<p>The input signature of the functor <b>MoreLabels.Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>type t</i></p>

<p>The type of the hashtable keys.</p>

<p><i>val equal</i> : <b>t -&gt;</b> <b>t -&gt; bool</b></p>
<p>The equality predicate used to compare keys.</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hashing function on keys. The first argument is the seed. It must be the case that if <b>equal x y</b> is true, then <b>seeded_hash seed x = seeded_hash seed y</b> for any value of <b>seed</b> . A suitable choice for <b>seeded_hash</b> is the function <b>MoreLabels.Hashtbl.seeded_hash</b> below.</p>
