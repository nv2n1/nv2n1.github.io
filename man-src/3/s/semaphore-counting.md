---
title: "Semaphore.Counting(3)"
name: "semaphore-counting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semaphore-counting/"
description: "Semaphore.Counting – no description"
---

<p>Semaphore.Counting – no description</p> <h2>Module</h2>
<p>Module Semaphore.Counting</p> <h2>Documentation</h2>
<p>Module <b>Counting</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>The type of counting semaphores.</p>

<p><i>val make</i> : <b>int -&gt; t</b></p>

<p><b>make n</b> returns a new counting semaphore, with initial value <b>n</b> . The initial value <b>n</b> must be nonnegative.</p>

<p><b>Raises Invalid_argument</b> if <b>n &lt; 0</b></p>

<p><i>val release</i> : <b>t -&gt; unit</b></p>

<p><b>release s</b> increments the value of semaphore <b>s</b> . If other threads are waiting on <b>s</b> , one of them is restarted. If the current value of <b>s</b> is equal to <b>max_int</b> , the value of the semaphore is unchanged and a <b>Sys_error</b> exception is raised to signal overflow.</p>

<p><b>Raises Sys_error</b> if the value of the semaphore would overflow <b>max_int</b></p>

<p><i>val acquire</i> : <b>t -&gt; unit</b></p>

<p><b>acquire s</b> blocks the calling thread until the value of semaphore <b>s</b> is not zero, then atomically decrements the value of <b>s</b> and returns.</p>

<p><i>val try_acquire</i> : <b>t -&gt; bool</b></p>

<p><b>try_acquire s</b> immediately returns <b>false</b> if the value of semaphore <b>s</b> is zero. Otherwise, the value of <b>s</b> is atomically decremented and <b>try_acquire s</b> returns <b>true</b> .</p>

<p><i>val get_value</i> : <b>t -&gt; int</b></p>

<p><b>get_value s</b> returns the current value of semaphore <b>s</b> . The current value can be modified at any time by concurrent <b>Semaphore.Counting.release</b> and <b>Semaphore.Counting.acquire</b> operations. Hence, the <b>get_value</b> operation is racy, and its result should only be used for debugging or informational messages.</p>
