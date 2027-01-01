---
title: "Pqueue.OrderedType(3)"
name: "pqueue-orderedtype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-orderedtype/"
description: "Pqueue.OrderedType – Input signature of the functors Pqueue.MakeMin and Pqueue.MakeMax."
---

<p>Pqueue.OrderedType – Input signature of the functors Pqueue.MakeMin and Pqueue.MakeMax.</p> <h2>Module type</h2>
<p>Module type Pqueue.OrderedType</p> <h2>Documentation</h2>
<p>Module type <b>OrderedType</b> <br/> = <b>sig end</b></p>

<p>Input signature of the functors <b>Pqueue.MakeMin</b> and <b>Pqueue.MakeMax</b> .</p>

<p><i>type t</i></p>

<p>The type of elements.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>A total ordering function to compare elements.</p>
<p>This is a two-argument function <b>f</b> such that <b>f e1 e2</b> is zero if the elements <b>e1</b> and <b>e2</b> are equal, <b>f e1 e2</b> is strictly negative if <b>e1</b> is smaller than <b>e2</b> , and <b>f e1</b> <br/> e2 is strictly positive if <b>e1</b> is greater than <b>e2</b> .</p>
<p>The generic structural comparison function <b>compare</b> is a suitable ordering function for element types such as <b>int</b> or <b>string</b> .</p>
