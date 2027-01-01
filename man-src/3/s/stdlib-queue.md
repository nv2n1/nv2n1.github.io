---
title: "Stdlib.Queue(3)"
name: "stdlib-queue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-queue/"
description: "Stdlib.Queue – no description"
---

<p>Stdlib.Queue – no description</p> <h2>Module</h2>
<p>Module Stdlib.Queue</p> <h2>Documentation</h2>
<p>Module <b>Queue</b> <br/> : <b>(module Stdlib__Queue)</b></p>

<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a queue may lead to an invalid queue state. Thus, concurrent accesses to queues must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>The type of queues containing elements of type <b>'a</b> .</p>

<p><i>exception Empty</i></p>

<p>Raised when <b>Queue.take</b> or <b>Queue.peek</b> is applied to an empty queue.</p>

<p><i>val create</i> : <b>unit -&gt; 'a t</b></p>
<p>Return a new queue, initially empty.</p>

<p><i>val add</i> : <b>'a -&gt; 'a t -&gt; unit</b></p>

<p><b>add x q</b> adds the element <b>x</b> at the end of the queue <b>q</b> .</p>

<p><i>val push</i> : <b>'a -&gt; 'a t -&gt; unit</b></p>

<p><b>push</b> is a synonym for <b>add</b> .</p>

<p><i>val take</i> : <b>'a t -&gt; 'a</b></p>

<p><b>take q</b> removes and returns the first element in queue <b>q</b> , or raises <b>Queue.Empty</b> if the queue is empty.</p>

<p><i>val take_opt</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>take_opt q</b> removes and returns the first element in queue <b>q</b> , or returns <b>None</b> if the queue is empty.</p>

<p><b>Since</b> 4.08</p>

<p><i>val pop</i> : <b>'a t -&gt; 'a</b></p>

<p><b>pop</b> is a synonym for <b>take</b> .</p>

<p><i>val peek</i> : <b>'a t -&gt; 'a</b></p>

<p><b>peek q</b> returns the first element in queue <b>q</b> , without removing it from the queue, or raises <b>Queue.Empty</b> if the queue is empty.</p>

<p><i>val peek_opt</i> : <b>'a t -&gt; 'a option</b></p>

<p><b>peek_opt q</b> returns the first element in queue <b>q</b> , without removing it from the queue, or returns <b>None</b> if the queue is empty.</p>

<p><b>Since</b> 4.08</p>

<p><i>val top</i> : <b>'a t -&gt; 'a</b></p>

<p><b>top</b> is a synonym for <b>peek</b> .</p>

<p><i>val drop</i> : <b>'a t -&gt; unit</b></p>

<p><b>drop q</b> removes the first element in queue <b>q</b> , or raises <b>Queue.Empty</b> if the queue is empty.</p>

<p><b>Since</b> 5.3</p>

<p><i>val clear</i> : <b>'a t -&gt; unit</b></p>
<p>Discard all elements from a queue.</p>

<p><i>val copy</i> : <b>'a t -&gt; 'a t</b></p>
<p>Return a copy of the given queue.</p>

<p><i>val is_empty</i> : <b>'a t -&gt; bool</b></p>
<p>Return <b>true</b> if the given queue is empty, <b>false</b> otherwise.</p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>
<p>Return the number of elements in a queue.</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a t -&gt; unit</b></p>

<p><b>iter f q</b> applies <b>f</b> in turn to all elements of <b>q</b> , from the least recently entered to the most recently entered. The queue itself is unchanged.</p>

<p><i>val fold</i> : <b>('acc -&gt; 'a -&gt; 'acc) -&gt; 'acc -&gt; 'a t -&gt; 'acc</b></p>

<p><b>fold f accu q</b> is equivalent to <b>List.fold_left f accu l</b> , where <b>l</b> is the list of <b>q</b> 's elements. The queue remains unchanged.</p>

<p><i>val transfer</i> : <b>'a t -&gt; 'a t -&gt; unit</b></p>

<p><b>transfer q1 q2</b> adds all of <b>q1</b> 's elements at the end of the queue <b>q2</b> , then clears <b>q1</b> . It is equivalent to the sequence <b>iter (fun x -&gt; add x q2) q1; clear q1</b> , but runs in constant time.</p>

 <h3>Iterators</h3>
<p><i>val to_seq</i> : <b>'a t -&gt; 'a Seq.t</b></p>
<p>Iterate on the queue, in front-to-back order. The behavior is not specified if the queue is modified during the iteration.</p>

<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>'a t -&gt; 'a Seq.t -&gt; unit</b></p>
<p>Add the elements from a sequence to the end of the queue.</p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>'a Seq.t -&gt; 'a t</b></p>
<p>Create a queue from a sequence.</p>

<p><b>Since</b> 4.07</p>

 <h3>Examples</h3> <h3>Basic Example</h3>
<p>A basic example:</p>
<pre>    # let q = Queue.create ()
    val q : '_weak1 Queue.t = &lt;abstr&gt;

    # Queue.push 1 q; Queue.push 2 q; Queue.push 3 q
    - : unit = ()

    # Queue.length q
    - : int = 3

    # Queue.pop q
    - : int = 1

    # Queue.pop q
    - : int = 2

    # Queue.pop q
    - : int = 3

    # Queue.pop q
    Exception: Stdlib.Queue.Empty.
    
</pre>
 <h3>Search Through a Graph</h3>
<p>For a more elaborate example, a classic algorithmic use of queues is to implement a BFS (breadth-first search) through a graph.</p>

<pre>     type graph = {
       edges: (int, int list) Hashtbl.t
     }

    (* Search in graph [g] using BFS, starting from node [start].
       It returns the first node that satisfies [p], or [None] if
       no node reachable from [start] satisfies [p].
    *)
    let search_for ~(g:graph) ~(start:int) (p:int -&gt; bool) : int option =
      let to_explore = Queue.create() in
      let explored = Hashtbl.create 16 in

      Queue.push start to_explore;
      let rec loop () =
        if Queue.is_empty to_explore then None
        else
          (* node to explore *)
          let node = Queue.pop to_explore in
          explore_node node

      and explore_node node =
        if not (Hashtbl.mem explored node) then (
          if p node then Some node (* found *)
          else (
            Hashtbl.add explored node ();
            let children =
              Hashtbl.find_opt g.edges node
              |&gt; Option.value ~default:[]
            in
            List.iter (fun child -&gt; Queue.push child to_explore) children;
            loop()
          )
        ) else loop()
      in
      loop()

    (* a sample graph *)
    let my_graph: graph =
      let edges =
        List.to_seq [
          1, [2;3];
          2, [10; 11];
          3, [4;5];
          5, [100];
          11, [0; 20];
        ]
        |&gt; Hashtbl.of_seq
      in {edges}

    # search_for ~g:my_graph ~start:1 (fun x -&gt; x = 30)
    - : int option = None

    # search_for ~g:my_graph ~start:1 (fun x -&gt; x &gt;= 15)
    - : int option = Some 20

    # search_for ~g:my_graph ~start:1 (fun x -&gt; x &gt;= 50)
    - : int option = Some 100
   
</pre>
