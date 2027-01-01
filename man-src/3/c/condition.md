---
title: "Condition(3)"
name: "condition"
section: "3"
letter: "c"
url: "/docs/linux/man/3-condition/"
description: "Condition – Condition variables."
---

<p>Condition – Condition variables.</p> <h2>Module</h2>
<p>Module Condition</p> <h2>Documentation</h2>
<p>Module <b>Condition</b> <br/> : <b>sig end</b></p>

<p>Condition variables.</p>
<p>Condition variables are useful when several threads wish to access a shared data structure that is protected by a mutex (a mutual exclusion lock).</p>
<p>A condition variable is a communication channel. On the receiver side, one or more threads can indicate that they wish to wait for a certain property to become true. On the sender side, a thread can signal that this property has become true, causing one (or more) waiting threads to be woken up.</p>
<p>For instance, in the implementation of a queue data structure, if a thread that wishes to extract an element finds that the queue is currently empty, then this thread waits for the queue to become nonempty. A thread that inserts an element into the queue signals that the queue has become nonempty. A condition variable is used for this purpose. This communication channel conveys the information that the property &quot;the queue is nonempty&quot; is true, or more accurately, may be true. (We explain below why the receiver of a signal cannot be certain that the property holds.)</p>
<p>To continue the example of the queue, assuming that the queue has a fixed maximum capacity, then a thread that wishes to insert an element may find that the queue is full. Then, this thread must wait for the queue to become not full, and a thread that extracts an element of the queue signals that the queue has become not full. Another condition variable is used for this purpose.</p>
<p>In short, a condition variable <b>c</b> is used to convey the information that a certain property P about a shared data structure D, protected by a mutex <b>m</b> , may be true.</p>
<p>Condition variables provide an efficient alternative to busy-waiting. When one wishes to wait for the property P to be true, instead of writing a busy-waiting loop:</p>
<pre>     Mutex.lock m;
     while not P do
       Mutex.unlock m; Mutex.lock m
     done;
     &lt;update the data structure&gt;;
     Mutex.unlock m
   
</pre><p>one uses <b>Condition.wait</b> in the body of the loop, as follows:</p><pre>     Mutex.lock m;
     while not P do
       Condition.wait c m
     done;
     &lt;update the data structure&gt;;
     Mutex.unlock m
   
</pre><p>The busy-waiting loop is inefficient because the waiting thread consumes processing time and creates contention of the mutex <b>m</b> . Calling <b>Condition.wait</b> allows the waiting thread to be suspended, so it does not consume any computing resources while waiting.</p><p>With a condition variable <b>c</b> , exactly one mutex <b>m</b> is associated. This association is implicit: the mutex <b>m</b> is not explicitly passed as an argument to <b>Condition.create</b> . It is up to the programmer to know, for each condition variable <b>c</b> , which is the associated mutex <b>m</b> .</p>
<p>With a mutex <b>m</b> , several condition variables can be associated. In the example of the bounded queue, one condition variable is used to indicate that the queue is nonempty, and another condition variable is used to indicate that the queue is not full.</p>
<p>With a condition variable <b>c</b> , exactly one logical property P should be associated. Examples of such properties include &quot;the queue is nonempty&quot; and &quot;the queue is not full&quot;. It is up to the programmer to keep track, for each condition variable, of the corresponding property P. A signal is sent on the condition variable <b>c</b> as an indication that the property P is true, or may be true. On the receiving end, however, a thread that is woken up cannot assume that P is true; after a call to <b>Condition.wait</b> terminates, one must explicitly test whether P is true. There are several reasons why this is so. One reason is that, between the moment when the signal is sent and the moment when a waiting thread receives the signal and is scheduled, the property P may be falsified by some other thread that is able to acquire the mutex <b>m</b> and alter the data structure D. Another reason is that spurious wakeups may occur: a waiting thread can be woken up even if no signal was sent.</p>
<p>Here is a complete example, where a mutex protects a sequential unbounded queue, and where a condition variable is used to signal that the queue is nonempty.</p>
<pre>     type 'a safe_queue =
       { queue : 'a Queue.t; mutex : Mutex.t; nonempty : Condition.t }

     let create () =
       { queue = Queue.create(); mutex = Mutex.create();
         nonempty = Condition.create() }

     let add v q =
       Mutex.lock q.mutex;
       let was_empty = Queue.is_empty q.queue in
       Queue.add v q.queue;
       if was_empty then Condition.broadcast q.nonempty;
       Mutex.unlock q.mutex

     let take q =
       Mutex.lock q.mutex;
       while Queue.is_empty q.queue do Condition.wait q.nonempty q.mutex done;
       let v = Queue.take q.queue in (* cannot fail since queue is nonempty *)
       Mutex.unlock q.mutex;
       v
   
</pre><p>Because the call to <b>Condition.broadcast</b> takes place inside the critical section, the following property holds whenever the mutex is unlocked: if the queue is nonempty, then no thread is waiting, or, in other words, if some thread is waiting, then the queue must be empty. This is a desirable property: if a thread that attempts to execute a <b>take</b> operation could remain suspended even though the queue is nonempty, that would be a problematic situation, known as a deadlock.</p>

<p><i>type t</i></p>

<p>The type of condition variables.</p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>

<p><b>create()</b> creates and returns a new condition variable. This condition variable should be associated (in the programmer's mind) with a certain mutex <b>m</b> and with a certain property P of the data structure that is protected by the mutex <b>m</b> .</p>

<p><i>val wait</i> : <b>t -&gt; Mutex.t -&gt; unit</b></p>
<p>The call <b>wait c m</b> is permitted only if <b>m</b> is the mutex associated with the condition variable <b>c</b> , and only if <b>m</b> is currently locked. This call atomically unlocks the mutex <b>m</b> and suspends the current thread on the condition variable <b>c</b> . This thread can later be woken up after the condition variable <b>c</b> has been signaled via <b>Condition.signal</b> or <b>Condition.broadcast</b> ; however, it can also be woken up for no reason. The mutex <b>m</b> is locked again before <b>wait</b> returns. One cannot assume that the property P associated with the condition variable <b>c</b> holds when <b>wait</b> returns; one must explicitly test whether P holds after calling <b>wait</b> .</p>

<p><i>val signal</i> : <b>t -&gt; unit</b></p>

<p><b>signal c</b> wakes up one of the threads waiting on the condition variable <b>c</b> , if there is one. If there is none, this call has no effect.</p>
<p>It is recommended to call <b>signal c</b> inside a critical section, that is, while the mutex <b>m</b> associated with <b>c</b> is locked.</p>

<p><i>val broadcast</i> : <b>t -&gt; unit</b></p>

<p><b>broadcast c</b> wakes up all threads waiting on the condition variable <b>c</b> . If there are none, this call has no effect.</p>
<p>It is recommended to call <b>broadcast c</b> inside a critical section, that is, while the mutex <b>m</b> associated with <b>c</b> is locked.</p>
