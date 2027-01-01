---
title: "Hashtbl.SeededHashedType(3)"
name: "hashtbl-seededhashedtype"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashtbl-seededhashedtype/"
description: "Hashtbl.SeededHashedType – The input signature of the functor Hashtbl.MakeSeeded."
---

<p>Hashtbl.SeededHashedType – The input signature of the functor Hashtbl.MakeSeeded.</p> <h2>Module type</h2>
<p>Module type Hashtbl.SeededHashedType</p> <h2>Documentation</h2>
<p>Module type <b>SeededHashedType</b> <br/> = <b>sig end</b></p>

<p>The input signature of the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>type t</i></p>

<p>The type of the hashtable keys.</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equality predicate used to compare keys.</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hashing function on keys. The first argument is the seed. It must be the case that if <b>equal x y</b> is true, then <b>seeded_hash seed x = seeded_hash seed y</b> for any value of <b>seed</b> . A suitable choice for <b>seeded_hash</b> is the function <b>Hashtbl.seeded_hash</b> below.</p>
