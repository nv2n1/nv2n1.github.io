---
title: "Pqueue.OrderedPolyType(3)"
name: "pqueue-orderedpolytype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-orderedpolytype/"
description: "Pqueue.OrderedPolyType – Input signature of the functors Pqueue.MakeMinPoly and Pqueue.MakeMaxPoly."
---

<p>Pqueue.OrderedPolyType – Input signature of the functors Pqueue.MakeMinPoly and Pqueue.MakeMaxPoly.</p> <h2>Module type</h2>
<p>Module type Pqueue.OrderedPolyType</p> <h2>Documentation</h2>
<p>Module type <b>OrderedPolyType</b> <br/> = <b>sig end</b></p>

<p>Input signature of the functors <b>Pqueue.MakeMinPoly</b> and <b>Pqueue.MakeMaxPoly</b> .</p>

<p><i>type</i> <b>'a</b> <i>t</i></p>

<p>The polymorphic type of elements.</p>

<p><i>val compare</i> : <b>'a t -&gt; 'b t -&gt; int</b></p>

<p><b>compare</b> is a total order on values of type <b>Pqueue.OrderedPolyType.t</b> .</p>
