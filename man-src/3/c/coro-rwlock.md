---
title: "Coro::RWLock(3)"
name: "coro-rwlock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-rwlock/"
description: "Coro::RWLock – reader/write locks"
---

<p>Coro::RWLock – reader/write locks</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 $lck = new Coro::RWLock;
 $lck-&gt;rdlock; # acquire read lock
 $lck-&gt;unlock; # unlock lock again
 # or:
 $lck-&gt;wrlock; # acquire write lock
 $lck-&gt;unlock; # unlock lock again
 # try a readlock
 if ($lck-&gt;tryrdlock) {
    ...;
    $l-&gt;unlock;
 }
 # try a write lock
 if ($lck-&gt;trywrlock) {
    ...;
    $l-&gt;unlock;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements reader/write locks. A read can be acquired for read by many coroutines in parallel as long as no writer has locked it (shared access). A single write lock can be acquired when no readers exist. RWLocks basically allow many concurrent readers (without writers) OR a single writer (but no readers).</p>
<p>You don't have to load &quot;Coro::RWLock&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>$l = new Coro::RWLock;</dt> 
<dd>Create a new reader/writer lock.</dd> 
<dt>$l-&gt;rdlock</dt> 
<dd>Acquire a read lock.</dd> 
<dt>$l-&gt;tryrdlock</dt> 
<dd>Try to acquire a read lock.</dd> 
<dt>$l-&gt;wrlock</dt> 
<dd>Acquire a write lock.</dd> 
<dt>$l-&gt;trywrlock</dt> 
<dd>Try to acquire a write lock.</dd> 
<dt>$l-&gt;unlock</dt> 
<dd>Give up a previous &quot;rdlock&quot; or &quot;wrlock&quot;.</dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
