---
title: "Stdlib.Pqueue(3)"
name: "stdlib-pqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-pqueue/"
description: "Stdlib.Pqueue – no description"
---

<p>Stdlib.Pqueue – no description</p> <h2>Module</h2>
<p>Module Stdlib.Pqueue</p> <h2>Documentation</h2>
<p>Module <b>Pqueue</b> <br/> : <b>(module Stdlib__Pqueue)</b></p>

<p><i>module type OrderedType =</i> <b>sig end</b></p>

<p>Input signature of the functors <b>Pqueue.MakeMin</b> and <b>Pqueue.MakeMax</b> .</p>

<p><i>module type Min =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Pqueue.MakeMin</b> .</p>

<p><i>module MakeMin :</i> <b>(E : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the min-priority queue structure given a totally ordered type for elements.</p>

<p><i>module type Max =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Pqueue.MakeMax</b> .</p>

<p><i>module MakeMax :</i> <b>(E : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the max-priority queue structure given a totally ordered type for elements.</p>

 <h3>Polymorphic priority queues</h3>
<p>The following, more complex functors create polymorphic queues of type <b>'a t</b> , just like other polymorphic containers (lists, arrays...). They require a notion of &quot;polymorphic elements&quot; <b>'a</b> <br/> elt that can be compared without depending on the values of <b>'a</b> .</p>
<p>One usage scenario is when the user wants to pass priorities separately from the value stored in the queue. This is done by using pairs <b>priority * 'a</b> as elements.</p>
<pre>      module Prio : OrderedType = ...

      module PrioQueue = Pqueue.MakeMinPoly(struct
        type 'a t = Prio.t * 'a
        let compare (p1, _) (p2, _) = Prio.compare p1 p2
      end)

      (* for example, we now have: *)
      PrioQueue.add: 'a PrioQueue.t -&gt; Prio.t * 'a -&gt; unit
      PrioQueue.min_elt: 'a PrioQueue.t -&gt; (Prio.t * 'a) option
    
</pre>
<p><i>module type OrderedPolyType =</i> <b>sig end</b></p>

<p>Input signature of the functors <b>Pqueue.MakeMinPoly</b> and <b>Pqueue.MakeMaxPoly</b> .</p>

<p><i>module type MinPoly =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Pqueue.MakeMinPoly</b> .</p>

<p><i>module MakeMinPoly :</i> <b>(E : OrderedPolyType) -&gt; sig end</b></p>

<p>Functor building an implementation of min-priority queues given a totally ordered type for the elements.</p>

<p><i>module type MaxPoly =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>Pqueue.MakeMaxPoly</b> .</p>

<p><i>module MakeMaxPoly :</i> <b>(E : OrderedPolyType) -&gt; sig end</b></p>

<p>Functor building an implementation of max-priority queues given a totally ordered type for the elements.</p>
