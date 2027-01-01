---
title: "Stdlib.Set(3)"
name: "stdlib-set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-set/"
description: "Stdlib.Set – no description"
---

<p>Stdlib.Set – no description</p> <h2>Module</h2>
<p>Module Stdlib.Set</p> <h2>Documentation</h2>
<p>Module <b>Set</b> <br/> : <b>(module Stdlib__Set)</b></p>

<p><i>module type OrderedType =</i> <b>sig end</b></p>

<p>Input signature of the functor <b>Set.Make</b> .</p>

<p><i>module type S =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Set.Make</b> .</p>

<p><i>module Make :</i> <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the set structure given a totally ordered type.</p>
