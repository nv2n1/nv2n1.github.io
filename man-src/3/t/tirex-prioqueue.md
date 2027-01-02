---
title: "Tirex::PrioQueue(3)"
name: "tirex-prioqueue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-prioqueue/"
description: "Tirex::PrioQueue – Queue for one priority"
---

<p>Tirex::PrioQueue – Queue for one priority</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::PrioQueue;
 my $pq = Tirex::PrioQueue-&gt;new(prio =&gt; 7);
 $pq-&gt;add($job);
 $pq-&gt;remove($job);
 $job = $pq-&gt;next();</code></pre><h2>DESCRIPTION</h2>
<p>PrioQueues hold all jobs with a certain priority. They are never accessed directly, only through a Tirex::Queue object.</p> <h2>METHODS</h2> <h3>Tirex::PrioQueue-&gt;new(prio =&gt; $prio);</h3>
<p>Create new priority queue object.</p> <h3>$pq-&gt;<b>size()</b></h3>
<p>Returns the size of the priority queue.</p> <h3>$pq-&gt;<b>empty()</b></h3>
<p>Is the priority queue empty?</p>
<p>Returns true if the queue is empty, false otherwise.</p> <h3>$pq-&gt;<b>reset()</b></h3>
<p>Reset the queue. All jobs on the queue will be lost!</p>
<p>Returns priority queue itself, so that calls can be chained.</p> <h3>$pq-&gt;add($job)</h3>
<p>Add job to priority queue. The job will only be added if the job priority and the queue priority are the same. This method will *not* check whether a job for the same metatile is already in the queue.</p>
<p>Returns the job if it was added, undef otherwise.</p> <h3>$pq-&gt;remove($job)</h3>
<p>Remove a job from the priority queue.</p>
<p>Returns the job or undef if the job was not on this queue.</p> <h3>$pq-&gt;<b>clean()</b></h3>
<p>The priority queue can have empty (undef) items in it where there was a real job that was removed when another job for the same metatile came in. This method will clean those empty items from the beginning and end of the queue. It is called from <b>remove()</b> and <b>next()</b> methods to ensure that there are no empty items at the beginning or end at any time.</p>
<p>Returns priority queue itself, so that calls can be chained.</p> <h3>$pq-&gt;<b>peek()</b></h3>
<p>Get first element of the priority queue without removing it.</p>
<p>Returns false if the queue is empty.</p> <h3>$pq-&gt;<b>next()</b></h3>
<p>Remove and return first element of the priority queue.</p>
<p>Returns false if there are no jobs in the queue.</p> <h3>$pq-&gt;<b>age_first()</b></h3>
<p>Returns age (in seconds) of first job in the priority queue. Age is the difference between current and request time.</p>
<p>Returns false if the priority queue is empty.</p> <h3>$pq-&gt;<b>age_last()</b></h3>
<p>Returns age (in seconds) of last job in the priority queue. Age is the difference between current and request time.</p>
<p>Returns false if the priority queue is empty.</p> <h3>$pq-&gt;<b>reset_maxsize()</b></h3>
<p>Reset maxsize. New maxsize will be equal to current size.</p>
<p>Returns new maxsize;</p> <h3>$pq-&gt;<b>remove_jobs_for_unknown_maps()</b></h3>
<p>Remove all jobs from this prioqueue where the map is undefined. This can happen after a reload of the config file, when a map was deleted from it.</p> <h3>$pq-&gt;<b>status()</b></h3>
<p>Return status of the priority queue.</p> <h2>SEE ALSO</h2>
<p>Tirex::Queue, Tirex::Job</p>
