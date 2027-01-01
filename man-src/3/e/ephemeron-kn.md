---
title: "Ephemeron.Kn(3)"
name: "ephemeron-kn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-kn/"
description: "Ephemeron.Kn – Ephemerons with arbitrary number of keys of the same type."
---

<p>Ephemeron.Kn – Ephemerons with arbitrary number of keys of the same type.</p> <h2>Module</h2>
<p>Module Ephemeron.Kn</p> <h2>Documentation</h2>
<p>Module <b>Kn</b> <br/> : <b>sig end</b></p>

<p>Ephemerons with arbitrary number of keys of the same type.</p>

<p><i>type</i> <b>('k, 'd)</b> <i>t</i></p>

<p>an ephemeron with an arbitrary number of keys of the same type</p>

<p><i>val make</i> : <b>'k array -&gt; 'd -&gt; ('k, 'd) t</b></p>
<p>Same as <b>Ephemeron.K1.make</b></p>

<p><i>val query</i> : <b>('k, 'd) t -&gt; 'k array -&gt; 'd option</b></p>
<p>Same as <b>Ephemeron.K1.query</b></p>

<p><i>module Make :</i> <b>(H : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table</p>

<p><i>module MakeSeeded :</i> <b>(H : Hashtbl.SeededHashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table. The seed is similar to the one of <b>Hashtbl.MakeSeeded</b> .</p>

<p><i>module Bucket :</i> <b>sig end</b></p>
