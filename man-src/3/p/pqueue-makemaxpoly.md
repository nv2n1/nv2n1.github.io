---
title: "Pqueue.MakeMaxPoly(3)"
name: "pqueue-makemaxpoly"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-makemaxpoly/"
description: "Pqueue.MakeMaxPoly – Functor building an implementation of max-priority queues given a totally ordered type for the elements."
---

<p>Pqueue.MakeMaxPoly – Functor building an implementation of max-priority queues given a totally ordered type for the elements.</p> <h2>Module</h2>
<p>Module Pqueue.MakeMaxPoly</p> <h2>Documentation</h2>
<p>Module <b>MakeMaxPoly</b> <br/> : <b>(E : OrderedPolyType) -&gt; sig end</b></p>

<p>Functor building an implementation of max-priority queues given a totally ordered type for the elements.</p>

<p><b>Parameters:</b></p>
<p>&quot;E&quot;</p>
<p><b>Pqueue.OrderedPolyType</b></p>

<p><i>type</i> <b>'a</b> <i>t</i></p>

<p><i>type</i> <b>'a</b> <i>elt</i></p>

<p><i>val create</i> : <b>unit -&gt; 'a t</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>

<p><i>val add</i> : <b>'a t -&gt; 'a elt -&gt; unit</b></p>

<p><i>val add_iter</i> : <b>'a t -&gt;</b> <b>(('a elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; unit</b></p>

<p><i>val max_elt</i> : <b>'a t -&gt; 'a elt option</b></p>

<p><i>val get_max_elt</i> : <b>'a t -&gt; 'a elt</b></p>

<p><i>val pop_max</i> : <b>'a t -&gt; 'a elt option</b></p>

<p><i>val remove_max</i> : <b>'a t -&gt; unit</b></p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><i>val of_array</i> : <b>'a elt array -&gt; 'a t</b></p>

<p><i>val of_list</i> : <b>'a elt list -&gt; 'a t</b></p>

<p><i>val of_iter</i> : <b>(('a elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; 'a t</b></p>

<p><i>val iter_unordered</i> : <b>('a elt -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><i>val fold_unordered</i> : <b>('acc -&gt; 'a elt -&gt; 'acc) -&gt;</b> <b>'acc -&gt; 'a t -&gt; 'acc</b></p>
