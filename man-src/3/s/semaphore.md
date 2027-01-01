---
title: "Semaphore(3)"
name: "semaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semaphore/"
description: "Semaphore – Semaphores"
---

<p>Semaphore – Semaphores</p> <h2>Module</h2>
<p>Module Semaphore</p> <h2>Documentation</h2>
<p>Module <b>Semaphore</b> <br/> : <b>sig end</b></p>

<p>Semaphores</p>
<p>A semaphore is a thread synchronization device that can be used to control access to a shared resource.</p>
<p>Two flavors of semaphores are provided: counting semaphores and binary semaphores.</p>

<p><b>Since</b> 4.12</p>

 <h3>Counting semaphores</h3>
<p>A counting semaphore is a counter that can be accessed concurrently by several threads. The typical use is to synchronize producers and consumers of a resource by counting how many units of the resource are available.</p>
<p>The two basic operations on semaphores are:</p>
<p>-&quot;release&quot; (also called &quot;V&quot;, &quot;post&quot;, &quot;up&quot;, and &quot;signal&quot;), which increments the value of the counter. This corresponds to producing one more unit of the shared resource and making it available to others.</p>
<p>-&quot;acquire&quot; (also called &quot;P&quot;, &quot;wait&quot;, &quot;down&quot;, and &quot;pend&quot;), which waits until the counter is greater than zero and decrements it. This corresponds to consuming one unit of the shared resource.</p>

<p><i>module Counting :</i> <b>sig end</b></p>

 <h3>Binary semaphores</h3>
<p>Binary semaphores are a variant of counting semaphores where semaphores can only take two values, 0 and 1.</p>
<p>A binary semaphore can be used to control access to a single shared resource, with value 1 meaning &quot;resource is available&quot; and value 0 meaning &quot;resource is unavailable&quot;.</p>
<p>The &quot;release&quot; operation of a binary semaphore sets its value to 1, and &quot;acquire&quot; waits until the value is 1 and sets it to 0.</p>
<p>A binary semaphore can be used instead of a mutex (see module <b>Mutex</b> ) when the mutex discipline (of unlocking the mutex from the thread that locked it) is too restrictive. The &quot;acquire&quot; operation corresponds to locking the mutex, and the &quot;release&quot; operation to unlocking it, but &quot;release&quot; can be performed in a thread different than the one that performed the &quot;acquire&quot;. Likewise, it is safe to release a binary semaphore that is already available.</p>
<p><i>module Binary :</i> <b>sig end</b></p>
