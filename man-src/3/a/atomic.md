---
title: "Atomic(3)"
name: "atomic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atomic/"
description: "Atomic – Atomic references."
---

<p>Atomic – Atomic references.</p> <h2>Module</h2>
<p>Module Atomic</p> <h2>Documentation</h2>
<p>Module <b>Atomic</b> <br/> : <b>sig end</b></p>

<p>Atomic references.</p>
<p>See <b>Atomic.examples</b> below. See 'Memory model: The hard bits' chapter in the manual.</p>

<p><b>Since</b> 4.12</p>

<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>An atomic (mutable) reference to a value of type <b>'a</b> .</p>

<p><i>val make</i> : <b>'a -&gt; 'a t</b></p>
<p>Create an atomic reference.</p>

<p><i>val make_contended</i> : <b>'a -&gt; 'a t</b></p>
<p>Create an atomic reference that is alone on a cache line. It occupies 4-16x the memory of one allocated with <b>make v</b> .</p>
<p>The primary purpose is to prevent false-sharing and the resulting performance degradation. When a CPU performs an atomic operation, it temporarily takes ownership of an entire cache line that contains the atomic reference. If multiple atomic references share the same cache line, modifying these disjoint memory regions simultaneously becomes impossible, which can create a bottleneck. Hence, as a general guideline, if an atomic reference is experiencing contention, assigning it its own cache line may enhance performance.</p>

<p><i>val get</i> : <b>'a t -&gt; 'a</b></p>
<p>Get the current value of the atomic reference.</p>

<p><i>val set</i> : <b>'a t -&gt; 'a -&gt; unit</b></p>
<p>Set a new value for the atomic reference.</p>

<p><i>val exchange</i> : <b>'a t -&gt; 'a -&gt; 'a</b></p>
<p>Set a new value for the atomic reference, and return the current value.</p>

<p><i>val compare_and_set</i> : <b>'a t -&gt; 'a -&gt; 'a -&gt; bool</b></p>

<p><b>compare_and_set r seen v</b> sets the new value of <b>r</b> to <b>v</b> only if its current value is physically equal to <b>seen</b> -- the comparison and the set occur atomically. Returns <b>true</b> if the comparison succeeded (so the set happened) and <b>false</b> otherwise.</p>

<p><i>val fetch_and_add</i> : <b>int t -&gt; int -&gt; int</b></p>

<p><b>fetch_and_add r n</b> atomically increments the value of <b>r</b> by <b>n</b> , and returns the current value (before the increment).</p>

<p><i>val incr</i> : <b>int t -&gt; unit</b></p>

<p><b>incr r</b> atomically increments the value of <b>r</b> by <b>1</b> .</p>

<p><i>val decr</i> : <b>int t -&gt; unit</b></p>

<p><b>decr r</b> atomically decrements the value of <b>r</b> by <b>1</b> .</p>

<p><i>module Loc :</i> <b>sig end</b></p>

<p>Atomic &quot;locations&quot;, such as record fields.</p>

 <h3>Examples</h3> <h3>Basic Thread Coordination</h3>
<p>A basic use case is to have global counters that are updated in a thread-safe way, for example to keep some sorts of metrics over IOs performed by the program. Another basic use case is to coordinate the termination of threads in a given program, for example when one thread finds an answer, or when the program is shut down by the user.</p>
<p>Here, for example, we're going to try to find a number whose hash satisfies a basic property. To do that, we'll run multiple threads which will try random numbers until they find one that works.</p>
<p>Of course the output below is a sample run and will change every time the program is run.</p>

<pre>    (* use for termination *)
    let stop_all_threads = Atomic.make false

    (* total number of individual attempts to find a number *)
    let num_attempts = Atomic.make 0

    (* find a number that satisfies [p], by... trying random numbers
       until one fits. *)
    let find_number_where (p:int -&gt; bool) =
      let rand = Random.State.make_self_init() in
      while not (Atomic.get stop_all_threads) do

        let n = Random.State.full_int rand max_int in
        ignore (Atomic.fetch_and_add num_attempts 1 : int);

        if p (Hashtbl.hash n) then (
          Printf.printf &quot;found %d (hash=%d)\n%!&quot; n (Hashtbl.hash n);
          Atomic.set stop_all_threads true; (* signal all threads to stop *)
        )
      done;;

    (* run multiple domains to search for a [n] where [hash n &lt;= 100] *)
    let () =
      let criterion n = n &lt;= 100 in
      let threads =
        Array.init 8
          (fun _ -&gt; Domain.spawn (fun () -&gt; find_number_where criterion))
      in
      Array.iter Domain.join threads;
      Printf.printf &quot;total number of attempts: %d\n%!&quot;
        (Atomic.get num_attempts) ;;

    - : unit = ()
    found 1651745641680046833 (hash=33)
    total number of attempts: 30230350
    
</pre>
 <h3>Treiber Stack</h3>
<p>Another example is a basic Treiber stack (a thread-safe stack) that can be safely shared between threads.</p>
<p>Note how both <b>push</b> and <b>pop</b> are recursive, because they attempt to swap the new stack (with one more, or one fewer, element) with the old stack. This is optimistic concurrency: each iteration of, say, <b>push stack x</b> gets the old stack <b>l</b> , and hopes that by the time it tries to replace <b>l</b> with <b>x::l</b> , nobody else has had time to modify the list. If the <b>compare_and_set</b> fails it means we were too optimistic, and must try again.</p>

<pre>    type 'a stack = 'a list Atomic.t

    let rec push (stack: _ stack) elt : unit =
      let cur = Atomic.get stack in
      let success = Atomic.compare_and_set stack cur (elt :: cur) in
      if not success then
        push stack elt

    let rec pop (stack: _ stack) : _ option =
      let cur = Atomic.get stack in
      match cur with
      | [] -&gt; None
      | x :: tail -&gt;
        let success = Atomic.compare_and_set stack cur tail in
        if success then Some x
        else pop stack

    # let st = Atomic.make []
    # push st 1
    - : unit = ()
    # push st 2
    - : unit = ()
    # pop st
    - : int option = Some 2
    # pop st
    - : int option = Some 1
    # pop st
    - : int option = None
    
</pre>
