---
title: "MoreLabels.Map.OrderedType(3)"
name: "morelabels-map-orderedtype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-map-orderedtype/"
description: "MoreLabels.Map.OrderedType – Input signature of the functor MoreLabels.Map.Make."
---

<p>MoreLabels.Map.OrderedType – Input signature of the functor MoreLabels.Map.Make.</p> <h2>Module type</h2>
<p>Module type MoreLabels.Map.OrderedType</p> <h2>Documentation</h2>
<p>Module type <b>OrderedType</b> <br/> = <b>sig end</b></p>

<p>Input signature of the functor <b>MoreLabels.Map.Make</b> .</p>

<p><i>type t</i></p>

<p>The type of the map keys.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>A total ordering function over the keys. This is a two-argument function <b>f</b> such that <b>f e1 e2</b> is zero if the keys <b>e1</b> and <b>e2</b> are equal, <b>f e1 e2</b> is strictly negative if <b>e1</b> is smaller than <b>e2</b> , and <b>f e1 e2</b> is strictly positive if <b>e1</b> is greater than <b>e2</b> . Example: a suitable ordering function is the generic structural comparison function <b>compare</b> .</p>
