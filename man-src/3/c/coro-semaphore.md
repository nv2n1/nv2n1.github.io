---
title: "Coro::Semaphore(3)"
name: "coro-semaphore"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-semaphore/"
description: "Coro::Semaphore – counting semaphores"
---

<p>Coro::Semaphore – counting semaphores</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 $sig = new Coro::Semaphore [initial value];
 $sig-&gt;down; # wait for signal
 # ... some other "thread"
 $sig-&gt;up;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements counting semaphores. You can initialize a mutex with any level of parallel users, that is, you can initialize a semaphore that can be &quot;down&quot;ed more than once until it blocks. There is no owner associated with semaphores, so one thread can &quot;down&quot; it while another can &quot;up&quot; it (or vice versa), &quot;up&quot; can be called before &quot;down&quot; and so on: the semaphore is really just an integer counter that optionally blocks when it is 0.</p>
<p>Counting semaphores are typically used to coordinate access to resources, with the semaphore count initialized to the number of free resources. Threads then increment the count when resources are added and decrement the count when resources are removed.</p>
<p>You don't have to load &quot;Coro::Semaphore&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>new [initial count]</dt> 
<dd>Creates a new semaphore object with the given initial lock count. The default lock count is 1, which means it is unlocked by default. Zero (or negative values) are also allowed, in which case the semaphore is locked by default.</dd> 
<dt>$sem-&gt;count</dt> 
<dd>Returns the current semaphore count. The semaphore can be down'ed without blocking when the count is strictly higher than 0.</dd> 
<dt>$sem-&gt;adjust ($diff)</dt> 
<dd>Atomically adds the amount given to the current semaphore count. If the count becomes positive, wakes up any waiters. Does not block if the count becomes negative, however.</dd> 
<dt>$sem-&gt;down</dt> 
<dd>Decrement the counter, therefore &quot;locking&quot; the semaphore. This method waits until the semaphore is available if the counter is zero or less.</dd> 
<dt>$sem-&gt;wait</dt> 
<dd>Similar to &quot;down&quot;, but does not actually decrement the counter. Instead, when this function returns, a following call to &quot;down&quot; or &quot;try&quot; is guaranteed to succeed without blocking, until the next thread switch (&quot;cede&quot; etc.). <p>Note that using &quot;wait&quot; is much less efficient than using &quot;down&quot;, so try to prefer &quot;down&quot; whenever possible.</p> </dd> 
<dt>$sem-&gt;wait ($callback)</dt> 
<dd>If you pass a callback argument to &quot;wait&quot;, it will not wait, but immediately return. The callback will be called as soon as the semaphore becomes available (which might be instantly), and gets passed the semaphore as first argument. <p>The callback might &quot;down&quot; the semaphore exactly once, might wake up other threads, but is <i>NOT</i> allowed to block (switch to other threads).</p> </dd> 
<dt>$sem-&gt;up</dt> 
<dd>Unlock the semaphore again.</dd> 
<dt>$sem-&gt;try</dt> 
<dd>Try to &quot;down&quot; the semaphore. Returns true when this was possible, otherwise return false and leave the semaphore unchanged.</dd> 
<dt>$sem-&gt;waiters</dt> 
<dd>In scalar context, returns the number of threads waiting for this semaphore. Might accidentally cause WW3 if called in other contexts, so don't use these.</dd> 
<dt>$guard = $sem-&gt;guard</dt> 
<dd>This method calls &quot;down&quot; and then creates a guard object. When the guard object is destroyed it automatically calls &quot;up&quot;.</dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
