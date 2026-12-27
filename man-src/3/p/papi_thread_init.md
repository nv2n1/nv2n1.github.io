---
title: "papi_thread_init(3)"
name: "papi_thread_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_thread_init/"
description: "PAPI_thread_init – Initialize thread support in the PAPI library."
---

<p>PAPI_thread_init – Initialize thread support in the PAPI library.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>*id_fn</i> Pointer to a function that returns current thread ID.</p>
<p><b>PAPI_thread_init</b> initializes thread support in the PAPI library. Applications that make no use of threads do not need to call this routine. This function MUST return a UNIQUE thread ID for every new thread/LWP created. The OpenMP call omp_get_thread_num() violates this rule, as the underlying LWPs may have been killed off by the run-time system or by a call to omp_set_num_threads() . In that case, it may still possible to use omp_get_thread_num() in conjunction with PAPI_unregister_thread() when the OpenMP thread has finished. However it is much better to use the underlying thread subsystem's call, which is pthread_self() on Linux platforms.</p>

<pre>if ( PAPI_thread_init(pthread_self) != PAPI_OK )
    exit(1);</pre>
<p><b>See also</b></p>
<p><b>PAPI_register_thread</b> <b>PAPI_unregister_thread</b> <b>PAPI_get_thr_specific</b> <b>PAPI_set_thr_specific</b> <b>PAPI_thread_id</b> <b>PAPI_list_threads</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
