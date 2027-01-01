---
title: "Pqueue.MinPoly(3)"
name: "pqueue-minpoly"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-minpoly/"
description: "Pqueue.MinPoly – Output signature of the functor Pqueue.MakeMinPoly."
---

<p>Pqueue.MinPoly – Output signature of the functor Pqueue.MakeMinPoly.</p> <h2>Module type</h2>
<p>Module type Pqueue.MinPoly</p> <h2>Documentation</h2>
<p>Module type <b>MinPoly</b> <br/> = <b>sig end</b></p>

<p>Output signature of the functor <b>Pqueue.MakeMinPoly</b> .</p>

<p><i>type</i> <b>'a</b> <i>t</i></p>

<p><i>type</i> <b>'a</b> <i>elt</i></p>

<p><i>val create</i> : <b>unit -&gt; 'a t</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>

<p><i>val add</i> : <b>'a t -&gt; 'a elt -&gt; unit</b></p>

<p><i>val add_iter</i> : <b>'a t -&gt;</b> <b>(('a elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; unit</b></p>

<p><i>val min_elt</i> : <b>'a t -&gt; 'a elt option</b></p>

<p><i>val get_min_elt</i> : <b>'a t -&gt; 'a elt</b></p>

<p><i>val pop_min</i> : <b>'a t -&gt; 'a elt option</b></p>

<p><i>val remove_min</i> : <b>'a t -&gt; unit</b></p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>

<p><i>val of_array</i> : <b>'a elt array -&gt; 'a t</b></p>

<p><i>val of_list</i> : <b>'a elt list -&gt; 'a t</b></p>

<p><i>val of_iter</i> : <b>(('a elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; 'a t</b></p>

<p><i>val iter_unordered</i> : <b>('a elt -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><i>val fold_unordered</i> : <b>('acc -&gt; 'a elt -&gt; 'acc) -&gt;</b> <b>'acc -&gt; 'a t -&gt; 'acc</b></p>
