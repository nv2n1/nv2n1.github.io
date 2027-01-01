---
title: "Pqueue.MakeMax(3)"
name: "pqueue-makemax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-makemax/"
description: "Pqueue.MakeMax – Functor building an implementation of the max-priority queue structure given a totally ordered type for elements."
---

<p>Pqueue.MakeMax – Functor building an implementation of the max-priority queue structure given a totally ordered type for elements.</p> <h2>Module</h2>
<p>Module Pqueue.MakeMax</p> <h2>Documentation</h2>
<p>Module <b>MakeMax</b> <br/> : <b>(E : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the max-priority queue structure given a totally ordered type for elements.</p>

<p><b>Parameters:</b></p>
<p>&quot;E&quot;</p>
<p><b>Pqueue.OrderedType</b></p>

<p><i>type t</i></p>

<p><i>type elt</i></p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>

<p><i>val length</i> : <b>t -&gt; int</b></p>

<p><i>val is_empty</i> : <b>t -&gt; bool</b></p>

<p><i>val add</i> : <b>t -&gt; elt -&gt; unit</b></p>

<p><i>val add_iter</i> : <b>t -&gt; ((elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; unit</b></p>

<p><i>val max_elt</i> : <b>t -&gt; elt option</b></p>

<p><i>val get_max_elt</i> : <b>t -&gt; elt</b></p>

<p><i>val pop_max</i> : <b>t -&gt; elt option</b></p>

<p><i>val remove_max</i> : <b>t -&gt; unit</b></p>

<p><i>val clear</i> : <b>t -&gt; unit</b></p>

<p><i>val copy</i> : <b>t -&gt; t</b></p>

<p><i>val of_array</i> : <b>elt array -&gt; t</b></p>

<p><i>val of_list</i> : <b>elt list -&gt; t</b></p>

<p><i>val of_iter</i> : <b>((elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; t</b></p>

<p><i>val iter_unordered</i> : <b>(elt -&gt; unit) -&gt; t -&gt; unit</b></p>

<p><i>val fold_unordered</i> : <b>('acc -&gt; elt -&gt; 'acc) -&gt; 'acc -&gt; t -&gt; 'acc</b></p>
