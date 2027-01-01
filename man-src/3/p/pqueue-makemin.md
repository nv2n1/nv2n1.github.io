---
title: "Pqueue.MakeMin(3)"
name: "pqueue-makemin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pqueue-makemin/"
description: "Pqueue.MakeMin – Functor building an implementation of the min-priority queue structure given a totally ordered type for elements."
---

<p>Pqueue.MakeMin – Functor building an implementation of the min-priority queue structure given a totally ordered type for elements.</p> <h2>Module</h2>
<p>Module Pqueue.MakeMin</p> <h2>Documentation</h2>
<p>Module <b>MakeMin</b> <br/> : <b>(E : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the min-priority queue structure given a totally ordered type for elements.</p>

<p><b>Parameters:</b></p>
<p>&quot;E&quot;</p>
<p><b>Pqueue.OrderedType</b></p>

 <h3>Min-priority queues</h3>
<p><i>type t</i></p>

<p>The type of priority queues.</p>

<p><i>type elt</i></p>

<p>The type of priority queue elements.</p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>
<p>Return a new priority queue, initially empty.</p>

<p><i>val length</i> : <b>t -&gt; int</b></p>
<p>Return the number of elements in a priority queue.</p>

<p><i>val is_empty</i> : <b>t -&gt; bool</b></p>

<p><b>is_empty q</b> is <b>true</b> iff <b>q</b> is empty, that is, iff <b>length q = 0</b> .</p>

<p><i>val add</i> : <b>t -&gt; elt -&gt; unit</b></p>

<p><b>add q x</b> adds the element <b>x</b> in the priority queue <b>q</b> .</p>

<p><i>val add_iter</i> : <b>t -&gt; ((elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; unit</b></p>

<p><b>add_iter q iter x</b> adds each element of <b>x</b> to the end of <b>q</b> . This is <b>iter (add q) x</b> .</p>

<p><i>val min_elt</i> : <b>t -&gt; elt option</b></p>

<p><b>min_elt q</b> is an element of <b>q</b> with minimal priority or <b>None</b> if the queue is empty. The queue is not modified.</p>

<p><i>val get_min_elt</i> : <b>t -&gt; elt</b></p>

<p><b>get_min_elt q</b> returns an element of <b>q</b> with minimal priority, or raises <b>Invalid_argument</b> if the queue is empty. The queue is not modified.</p>

<p><i>val pop_min</i> : <b>t -&gt; elt option</b></p>

<p><b>pop_min q</b> removes and returns an element in queue <b>q</b> with minimal priority, or returns <b>None</b> if the queue is empty.</p>

<p><i>val remove_min</i> : <b>t -&gt; unit</b></p>

<p><b>remove_min q</b> removes an element in queue <b>q</b> with minimal priority. It does nothing if <b>q</b> is empty.</p>

<p><i>val clear</i> : <b>t -&gt; unit</b></p>

<p><b>clear q</b> removes all elements from <b>q</b> .</p>

<p><i>val copy</i> : <b>t -&gt; t</b></p>

<p><b>copy q</b> is a new priority queue with the same elements <b>q</b> has.</p>

 <h3>Conversions from other data structures</h3>
<p><i>val of_array</i> : <b>elt array -&gt; t</b></p>

<p><b>of_array a</b> returns a new priority queue containing the elements of array <b>a</b> . Runs in linear time.</p>

<p><i>val of_list</i> : <b>elt list -&gt; t</b></p>

<p><b>of_list l</b> returns a new priority queue containing the elements of list <b>l</b> . Runs in linear time.</p>

<p><i>val of_iter</i> : <b>((elt -&gt; unit) -&gt; 'x -&gt; unit) -&gt; 'x -&gt; t</b></p>

<p><b>of_iter iter x</b> returns a new priority queue containing the elements of <b>x</b> , obtained from <b>iter</b> .</p>
<p>For example, <b>of_iter Seq.iter s</b> returns a new priority queue containing all the elements of the sequence <b>s</b> (provided it is finite).</p>
<p>Runs in linear time (excluding the time spent in <b>iter</b> ).</p>

 <h3>Iteration</h3>
<p>The order in which the elements of a priority queue are traversed is unspecified.</p>
<p>It is a programming error to mutate a priority queue (by adding or removing elements) during an iteration of the queue. Such an error may be detected and signaled by the backing dynamic array implementation, but this is not guaranteed.</p>
<p><i>val iter_unordered</i> : <b>(elt -&gt; unit) -&gt; t -&gt; unit</b></p>

<p><b>iter_unordered f q</b> applies <b>f</b> to all elements in <b>q</b> . The order in which the elements are passed to <b>f</b> is unspecified.</p>
<p>The behavior is not specified if the priority queue is modified by <b>f</b> during the iteration.</p>

<p><i>val fold_unordered</i> : <b>('acc -&gt; elt -&gt; 'acc) -&gt; 'acc -&gt; t -&gt; 'acc</b></p>

<p><b>fold_unordered f accu q</b> is <b>(f (... (f (f accu x1) x2) ...)</b> <br/> xn) where <b>x1,x2,...,xn</b> are the elements of <b>q</b> . The order in which the elements are passed to <b>f</b> is unspecified.</p>
<p>The behavior is not specified if the priority queue is modified by <b>f</b> during the iteration.</p>
