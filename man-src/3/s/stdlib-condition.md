---
title: "Stdlib.Condition(3)"
name: "stdlib-condition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-condition/"
description: "Stdlib.Condition – no description"
---

<p>Stdlib.Condition – no description</p> <h2>Module</h2>
<p>Module Stdlib.Condition</p> <h2>Documentation</h2>
<p>Module <b>Condition</b> <br/> : <b>(module Stdlib__Condition)</b></p>

<p><i>type t</i></p>

<p>The type of condition variables.</p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>

<p><b>create()</b> creates and returns a new condition variable. This condition variable should be associated (in the programmer's mind) with a certain mutex <b>m</b> and with a certain property P of the data structure that is protected by the mutex <b>m</b> .</p>

<p><i>val wait</i> : <b>t -&gt; Mutex.t -&gt; unit</b></p>
<p>The call <b>wait c m</b> is permitted only if <b>m</b> is the mutex associated with the condition variable <b>c</b> , and only if <b>m</b> is currently locked. This call atomically unlocks the mutex <b>m</b> and suspends the current thread on the condition variable <b>c</b> . This thread can later be woken up after the condition variable <b>c</b> has been signaled via <b>Condition.signal</b> or <b>Condition.broadcast</b> ; however, it can also be woken up for no reason. The mutex <b>m</b> is locked again before <b>wait</b> returns. One cannot assume that the property P associated with the condition variable <b>c</b> holds when <b>wait</b> returns; one must explicitly test whether P holds after calling <b>wait</b> .</p>

<p><i>val signal</i> : <b>t -&gt; unit</b></p>

<p><b>signal c</b> wakes up one of the threads waiting on the condition variable <b>c</b> , if there is one. If there is none, this call has no effect.</p>
<p>It is recommended to call <b>signal c</b> inside a critical section, that is, while the mutex <b>m</b> associated with <b>c</b> is locked.</p>

<p><i>val broadcast</i> : <b>t -&gt; unit</b></p>

<p><b>broadcast c</b> wakes up all threads waiting on the condition variable <b>c</b> . If there are none, this call has no effect.</p>
<p>It is recommended to call <b>broadcast c</b> inside a critical section, that is, while the mutex <b>m</b> associated with <b>c</b> is locked.</p>
