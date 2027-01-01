---
title: "Semaphore.Binary(3)"
name: "semaphore-binary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semaphore-binary/"
description: "Semaphore.Binary – no description"
---

<p>Semaphore.Binary – no description</p> <h2>Module</h2>
<p>Module Semaphore.Binary</p> <h2>Documentation</h2>
<p>Module <b>Binary</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>The type of binary semaphores.</p>

<p><i>val make</i> : <b>bool -&gt; t</b></p>

<p><b>make b</b> returns a new binary semaphore. If <b>b</b> is <b>true</b> , the initial value of the semaphore is 1, meaning &quot;available&quot;. If <b>b</b> is <b>false</b> , the initial value of the semaphore is 0, meaning &quot;unavailable&quot;.</p>

<p><i>val release</i> : <b>t -&gt; unit</b></p>

<p><b>release s</b> sets the value of semaphore <b>s</b> to 1, putting it in the &quot;available&quot; state. If other threads are waiting on <b>s</b> , one of them is restarted.</p>

<p><i>val acquire</i> : <b>t -&gt; unit</b></p>

<p><b>acquire s</b> blocks the calling thread until the semaphore <b>s</b> has value 1 (is available), then atomically sets it to 0 and returns.</p>

<p><i>val try_acquire</i> : <b>t -&gt; bool</b></p>

<p><b>try_acquire s</b> immediately returns <b>false</b> if the semaphore <b>s</b> has value 0. If <b>s</b> has value 1, its value is atomically set to 0 and <b>try_acquire s</b> returns <b>true</b> .</p>
