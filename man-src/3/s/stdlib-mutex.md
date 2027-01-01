---
title: "Stdlib.Mutex(3)"
name: "stdlib-mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-mutex/"
description: "Stdlib.Mutex – no description"
---

<p>Stdlib.Mutex – no description</p> <h2>Module</h2>
<p>Module Stdlib.Mutex</p> <h2>Documentation</h2>
<p>Module <b>Mutex</b> <br/> : <b>(module Stdlib__Mutex)</b></p>

<p><i>type t</i></p>

<p>The type of mutexes.</p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>
<p>Return a new mutex.</p>

<p><i>val lock</i> : <b>t -&gt; unit</b></p>
<p>Lock the given mutex. Only one thread can have the mutex locked at any time. A thread that attempts to lock a mutex already locked by another thread will suspend until the other thread unlocks the mutex.</p>

<p><b>Before4.12</b></p>
<p><b>Sys_error</b> was not raised for recursive locking (platform-dependent behaviour)</p>

<p><b>Raises Sys_error</b> if the mutex is already locked by the thread calling <b>Mutex.lock</b> .</p>

<p><i>val try_lock</i> : <b>t -&gt; bool</b></p>
<p>Same as <b>Mutex.lock</b> , but does not suspend the calling thread if the mutex is already locked: just return <b>false</b> immediately in that case. If the mutex is unlocked, lock it and return <b>true</b> .</p>

<p><i>val unlock</i> : <b>t -&gt; unit</b></p>
<p>Unlock the given mutex. Other threads suspended trying to lock the mutex will restart. The mutex must have been previously locked by the thread that calls <b>Mutex.unlock</b> .</p>

<p><b>Before4.12</b></p>
<p><b>Sys_error</b> was not raised when unlocking an unlocked mutex or when unlocking a mutex from a different thread.</p>

<p><b>Raises Sys_error</b> if the mutex is unlocked or was locked by another thread.</p>

<p><i>val protect</i> : <b>t -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>protect mutex f</b> runs <b>f()</b> in a critical section where <b>mutex</b> is locked (using <b>Mutex.lock</b> ); it then takes care of releasing <b>mutex</b> , whether <b>f()</b> returned a value or raised an exception.</p>
<p>The unlocking operation is guaranteed to always takes place, even in the event an asynchronous exception (e.g. <b>Sys.Break</b> ) is raised in some signal handler.</p>

<p><b>Since</b> 5.1</p>
