---
title: "Ephemeron.K1(3)"
name: "ephemeron-k1"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron-k1/"
description: "Ephemeron.K1 – Ephemerons with one key."
---

<p>Ephemeron.K1 – Ephemerons with one key.</p> <h2>Module</h2>
<p>Module Ephemeron.K1</p> <h2>Documentation</h2>
<p>Module <b>K1</b> <br/> : <b>sig end</b></p>

<p>Ephemerons with one key.</p>

<p><i>type</i> <b>('k, 'd)</b> <i>t</i></p>

<p>an ephemeron with one key</p>

<p><i>val make</i> : <b>'k -&gt; 'd -&gt; ('k, 'd) t</b></p>

<p><b>Ephemeron.K1.make k d</b> creates an ephemeron with key <b>k</b> and data <b>d</b> .</p>

<p><i>val query</i> : <b>('k, 'd) t -&gt; 'k -&gt; 'd option</b></p>

<p><b>Ephemeron.K1.query eph key</b> returns <b>Some x</b> (where <b>x</b> is the ephemeron's data) if <b>key</b> is physically equal to <b>eph</b> 's key, and <b>None</b> if <b>eph</b> is empty or <b>key</b> is not equal to <b>eph</b> 's key.</p>

<p><i>module Make :</i> <b>(H : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table</p>

<p><i>module MakeSeeded :</i> <b>(H : Hashtbl.SeededHashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of a weak hash table. The seed is similar to the one of <b>Hashtbl.MakeSeeded</b> .</p>

<p><i>module Bucket :</i> <b>sig end</b></p>
