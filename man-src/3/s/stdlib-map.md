---
title: "Stdlib.Map(3)"
name: "stdlib-map"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-map/"
description: "Stdlib.Map – no description"
---

<p>Stdlib.Map – no description</p> <h2>Module</h2>
<p>Module Stdlib.Map</p> <h2>Documentation</h2>
<p>Module <b>Map</b> <br/> : <b>(module Stdlib__Map)</b></p>

<p><i>module type OrderedType =</i> <b>sig end</b></p>

<p>Input signature of the functor <b>Map.Make</b> .</p>

<p><i>module type S =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Map.Make</b> .</p>

<p><i>module Make :</i> <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the map structure given a totally ordered type.</p>
