---
title: "Stdlib.Ephemeron(3)"
name: "stdlib-ephemeron"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-ephemeron/"
description: "Stdlib.Ephemeron – no description"
---

<p>Stdlib.Ephemeron – no description</p> <h2>Module</h2>
<p>Module Stdlib.Ephemeron</p> <h2>Documentation</h2>
<p>Module <b>Ephemeron</b> <br/> : <b>(module Stdlib__Ephemeron)</b></p>

<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a weak hash table may lead to an invalid weak hash table state. Thus, concurrent accesses to a weak hash table must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>module type S =</i> <b>sig end</b></p>

<p>The output signature of the functors <b>Ephemeron.K1.Make</b> and <b>Ephemeron.K2.Make</b> . These hash tables are weak in the keys. If all the keys of a binding are alive the binding is kept, but if one of the keys of the binding is dead then the binding is removed.</p>

<p><i>module type SeededS =</i> <b>sig end</b></p>

<p>The output signature of the functors <b>Ephemeron.K1.MakeSeeded</b> and <b>Ephemeron.K2.MakeSeeded</b> .</p>

<p><i>module K1 :</i> <b>sig end</b></p>

<p>Ephemerons with one key.</p>

<p><i>module K2 :</i> <b>sig end</b></p>

<p>Ephemerons with two keys.</p>

<p><i>module Kn :</i> <b>sig end</b></p>

<p>Ephemerons with arbitrary number of keys of the same type.</p>
