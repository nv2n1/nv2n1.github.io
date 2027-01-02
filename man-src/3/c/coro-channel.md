---
title: "Coro::Channel(3)"
name: "coro-channel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-channel/"
description: "Coro::Channel – message queues"
---

<p>Coro::Channel – message queues</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 $q1 = new Coro::Channel &lt;maxsize&gt;;
 $q1-&gt;put ("xxx");
 print $q1-&gt;get;
 die unless $q1-&gt;size;</code></pre><h2>DESCRIPTION</h2>
<p>A Coro::Channel is the equivalent of a unix pipe (and similar to amiga message ports): you can put things into it on one end and read things out of it from the other end. If the capacity of the Channel is maxed out writers will block. Both ends of a Channel can be read/written from by as many coroutines as you want concurrently.</p>
<p>You don't have to load &quot;Coro::Channel&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>$q = new Coro:Channel $maxsize</dt> 
<dd>Create a new channel with the given maximum size (practically unlimited if &quot;maxsize&quot; is omitted or zero). Giving a size of one gives you a traditional channel, i.e. a queue that can store only a single element (which means there will be no buffering, and &quot;put&quot; will wait until there is a corresponding &quot;get&quot; call). To buffer one element you have to specify 2, and so on.</dd> 
<dt>$q-&gt;put ($scalar)</dt> 
<dd>Put the given scalar into the queue.</dd> 
<dt>$q-&gt;get</dt> 
<dd>Return the next element from the queue, waiting if necessary.</dd> 
<dt>$q-&gt;shutdown</dt> 
<dd>Shuts down the Channel by pushing a virtual end marker onto it: This changes the behaviour of the Channel when it becomes or is empty to return &quot;undef&quot;, almost as if infinitely many &quot;undef&quot; elements had been put into the queue. <p>Specifically, this function wakes up any pending &quot;get&quot; calls and lets them return &quot;undef&quot;, the same on future &quot;get&quot; calls. &quot;size&quot; will return the real number of stored elements, though.</p> <p>Another way to describe the behaviour is that &quot;get&quot; calls will not block when the queue becomes empty but immediately return &quot;undef&quot;. This means that calls to &quot;put&quot; will work normally and the data will be returned on subsequent &quot;get&quot; calls.</p> <p>This method is useful to signal the end of data to any consumers, quite similar to an end of stream on e.g. a tcp socket: You have one or more producers that &quot;put&quot; data into the Channel and one or more consumers who &quot;get&quot; them. When all producers have finished producing data, a call to &quot;shutdown&quot; signals this fact to any consumers.</p> <p>A common implementation uses one or more threads that &quot;get&quot; from a channel until it returns &quot;undef&quot;. To clean everything up, first &quot;shutdown&quot; the channel, then &quot;join&quot; the threads.</p> </dd> 
<dt>$q-&gt;size</dt> 
<dd>Return the number of elements waiting to be consumed. Please note that:  <pre>  if ($q-&gt;size) {
     my $data = $q-&gt;get;
     ...
  }
    </pre> <p>is <i>not</i> a race condition but instead works just fine. Note that the number of elements that wait can be larger than $maxsize, as it includes any coroutines waiting to put data into the channel (but not any shutdown condition).</p> <p>This means that the number returned is <i>precisely</i> the number of calls to &quot;get&quot; that will succeed instantly and return some data. Calling &quot;shutdown&quot; has no effect on this number.</p> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
