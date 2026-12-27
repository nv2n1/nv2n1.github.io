---
title: "papi_register_thread(3)"
name: "papi_register_thread"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_register_thread/"
description: "PAPI_register_thread – Notify PAPI that a thread has 'appeared'."
---

<p>PAPI_register_thread – Notify PAPI that a thread has 'appeared'.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int <b>PAPI_register_thread</b> (void);</p>
<p>PAPI_register_thread() should be called when the user wants to force PAPI to initialize a thread that PAPI has not seen before.</p>
<p>Usually this is not necessary as PAPI implicitly detects the thread when an eventset is created or other thread local PAPI functions are called. However, it can be useful for debugging and performance enhancements in the run-time systems of performance tools.</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOMEM</i> Space could not be allocated to store the new thread information.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ECMP</i> Hardware counters for this thread could not be initialized.</p>
<p><b>See also</b></p>
<p><b>PAPI_unregister_thread</b></p><p><b>PAPI_thread_id</b></p>
<p><b>PAPI_thread_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
