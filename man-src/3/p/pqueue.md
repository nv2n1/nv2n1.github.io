---
title: "Pqueue(3)"
name: "pqueue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue/"
description: "Pqueue – Priority queues."
---

<p>Pqueue – Priority queues.</p> <h2>Module</h2>
<p>Module Pqueue</p> <h2>Documentation</h2>
<p>Module <b>Pqueue</b> <br/> : <b>sig end</b></p>

<p>Priority queues.</p>
<p>The <b>Pqueue</b> module implements a data structure of priority queues, given a totally ordered type for elements. This is a mutable data structure. Both min- and max-priority queues are provided.</p>
<p>The implementation uses a heap stored in a dynamic array, and is therefore reasonably efficient: accessing the minimum (resp. maximum) element takes constant time, and insertion and removal take time logarithmic in the size of the priority queue. Note that <b>of_array</b> runs in linear time (and thus must be preferred to repeated insertions with <b>add</b> ).</p>
<p>It is fine to have several elements with the same priority. Nothing is guaranteed regarding the order in which they will be popped. However, it is guaranteed that the element returned by <b>min_elt</b> (or <b>get_min_elt</b> ) is the one that is removed from the priority queue by <b>pop_min</b> (or <b>remove_min</b> ). This is important in many algorithms, (e.g. when peeking at several priority queues and then selecting one to remove from).</p>

<p><b>Since</b> 5.4</p>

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
