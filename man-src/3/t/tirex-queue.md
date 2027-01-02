---
title: "Tirex::Queue(3)"
name: "tirex-queue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-queue/"
description: "Tirex::Queue – Job queue for Tirex system"
---

<p>Tirex::Queue – Job queue for Tirex system</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Queue;
 my $q = Tirex::Queue-&gt;new();
 $q-&gt;add( Tirex::Job-&gt;new(...) );
 my $job = $q-&gt;next();</code></pre><h2>DESCRIPTION</h2>
<p>Tirex::Queue implements a prioritized queue of Tirex::Job items.</p> <h2>METHODS</h2> <h3>Tirex::Queue-&gt;<b>new()</b></h3>
<p>Create new Tirex queue object. Normally, this can not fail.</p> <h3>$queue-&gt;<b>reset()</b></h3>
<p>Reset the queue. All jobs on the queue will be lost!</p>
<p>Returns queue itself, so that calls can be chained.</p> <h3>$queue-&gt;<b>size()</b></h3>
<p>Returns the size of the queue.</p>
<p>There can be jobs on the queue that are already expired, they will still be counted in this size value.</p> <h3>$queue-&gt;<b>empty()</b></h3>
<p>Is the queue empty?</p>
<p>Returns true if the queue is empty, false otherwise.</p> <h3>$queue-&gt;<b>status()</b></h3>
<p>Return status of the queue.</p> <h3>$queue-&gt;add($job1, $job2, ...)</h3>
<p>Adds one or more jobs to the queue. You can also call it with an array reference and all jobs inside the array will be added to the queue.</p>
<p>Returns queue itself, so that calls can be chained.</p> <h3>$queue-&gt;in_queue($job)</h3>
<p>Is this metatile already in the queue? Returns the job that is in the queue or undef, if its not in there.</p> <h3>$queue-&gt;<b>next()</b></h3>
<p>Removes the topmost job from the queue and return it. Returns undef if the queue is empty.</p> <h3>$queue-&gt;<b>peek()</b></h3>
<p>Peek at the topmost job from the queue and return it. Does not remove the job from queue. Returns undef if the queue is empty.</p> <h3>$pq-&gt;<b>reset_maxsize()</b></h3>
<p>Reset maxsize. New maxsize will be equal to current size.</p>
<p>Returns new maxsize;</p> <h3>$pq-&gt;<b>remove_jobs_for_unknown_maps()</b></h3>
<p>Remove all jobs from this prioqueue where the map is undefined. This can happen after a reload of the config file, when a map was deleted from it.</p> <h2>SEE ALSO</h2>
<p>Tirex::PrioQueue, Tirex::Job</p>
