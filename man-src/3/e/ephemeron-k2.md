---
title: "Ephemeron.K2(3)"
name: "ephemeron-k2"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-k2/"
description: "Ephemeron.K2 – Ephemerons with two keys."
---

<p>Ephemeron.K2 – Ephemerons with two keys.</p> <h2>Module</h2>
<p>Module Ephemeron.K2</p> <h2>Documentation</h2>
<p>Module <b>K2</b> <br/> : <b>sig end</b></p>

<p>Ephemerons with two keys.</p>

<p><i>type</i> <b>('k1, 'k2, 'd)</b> <i>t</i></p>

<p>an ephemeron with two keys</p>

<p><i>val make</i> : <b>'k1 -&gt; 'k2 -&gt; 'd -&gt; ('k1, 'k2, 'd) t</b></p>
<p>Same as <b>Ephemeron.K1.make</b></p>

<p><i>val query</i> : <b>('k1, 'k2, 'd) t -&gt; 'k1 -&gt; 'k2 -&gt; 'd option</b></p>
<p>Same as <b>Ephemeron.K1.query</b></p>

<p><i>module Make :</i> <b>(H1 : Hashtbl.HashedType) (H2 : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table</p>

<p><i>module MakeSeeded :</i> <b>(H1 : Hashtbl.SeededHashedType) (H2 : Hashtbl.SeededHashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table. The seed is similar to the one of <b>Hashtbl.MakeSeeded</b> .</p>

<p><i>module Bucket :</i> <b>sig end</b></p>
