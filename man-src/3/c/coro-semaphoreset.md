---
title: "Coro::SemaphoreSet(3)"
name: "coro-semaphoreset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-semaphoreset/"
description: "Coro::SemaphoreSet – efficient set of counting semaphores"
---

<p>Coro::SemaphoreSet – efficient set of counting semaphores</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 $sig = new Coro::SemaphoreSet [initial value];
 $sig-&gt;down ("semaphoreid"); # wait for signal
 # ... some other "thread"
 $sig-&gt;up ("semaphoreid");</code></pre><h2>DESCRIPTION</h2>
<p>This module implements sets of counting semaphores (see Coro::Semaphore). It is nothing more than a hash with normal semaphores as members, but is more efficiently managed.</p>
<p>This is useful if you want to allow parallel tasks to run in parallel but not on the same problem. Just use a SemaphoreSet and lock on the problem identifier.</p>
<p>You don't have to load &quot;Coro::SemaphoreSet&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>new [initial count]</dt> 
<dd>Creates a new semaphore set with the given initial lock count for each individual semaphore. See Coro::Semaphore.</dd> 
<dt>$semset-&gt;down ($id)</dt> 
<dd>Decrement the counter, therefore &quot;locking&quot; the named semaphore. This method waits until the semaphore is available if the counter is zero.</dd> 
<dt>$semset-&gt;up ($id)</dt> 
<dd>Unlock the semaphore again. If the semaphore reaches the default count for this set and has no waiters, the space allocated for it will be freed.</dd> 
<dt>$semset-&gt;try ($id)</dt> 
<dd>Try to &quot;down&quot; the semaphore. Returns true when this was possible, otherwise return false and leave the semaphore unchanged.</dd> 
<dt>$semset-&gt;count ($id)</dt> 
<dd>Return the current semaphore count for the specified semaphore.</dd> 
<dt>$semset-&gt;waiters ($id)</dt> 
<dd>Returns the number (in scalar context) or list (in list context) of waiters waiting on the specified semaphore.</dd> 
<dt>$semset-&gt;wait ($id)</dt> 
<dd>Same as Coro::Semaphore::wait on the specified semaphore.</dd> 
<dt>$guard = $semset-&gt;guard ($id)</dt> 
<dd>This method calls &quot;down&quot; and then creates a guard object. When the guard object is destroyed it automatically calls &quot;up&quot;.</dd> 
<dt>$semaphore = $semset-&gt;sem ($id)</dt> 
<dd>This SemaphoreSet version is based on Coro::Semaphore's. This function creates (if necessary) the underlying Coro::Semaphore object and returns it. You may legally call any Coro::Semaphore method on it, but note that calling &quot;$semset-&gt;up&quot; can invalidate the returned semaphore.</dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
