---
title: "Identifiable.Set.T(3)"
name: "identifiable-set-t"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-set-t/"
description: "Identifiable.Set.T – no description"
---

<p>Identifiable.Set.T – no description</p> <h2>Module</h2>
<p>Module Identifiable.Set.T</p> <h2>Documentation</h2>
<p>Module <b>T</b> <br/> : <b>Set.OrderedType</b></p>

<p><i>type t</i></p>

<p>The type of the set elements.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>A total ordering function over the set elements. This is a two-argument function <b>f</b> such that <b>f e1 e2</b> is zero if the elements <b>e1</b> and <b>e2</b> are equal, <b>f e1 e2</b> is strictly negative if <b>e1</b> is smaller than <b>e2</b> , and <b>f e1 e2</b> is strictly positive if <b>e1</b> is greater than <b>e2</b> . Example: a suitable ordering function is the generic structural comparison function <b>compare</b> .</p>
