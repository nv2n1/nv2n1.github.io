---
title: "papi_get_thr_specific(3)"
name: "papi_get_thr_specific"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_thr_specific/"
description: "PAPI_get_thr_specific – Retrieve a pointer to a thread specific data structure."
---

<p>PAPI_get_thr_specific – Retrieve a pointer to a thread specific data structure.</p>
  <h2>Detailed Description</h2>
<p><b>Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_get_thr_specific( int tag, void **ptr );</p>
<p><b>Parameters</b></p>
<p><i>tag</i> An identifier, the value of which is either PAPI_USR1_TLS or PAPI_USR2_TLS. This identifier indicates which of several data structures associated with this thread is to be accessed.
<br/>
<i>ptr</i> A pointer to the memory containing the data structure.</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> The <i>tag</i> argument is out of range.</p>
<p>In C, <b>PAPI_get_thr_specific</b> <b>PAPI_get_thr_specific</b> will retrieve the pointer from the array with index <i>tag</i>. There are 2 user available locations and <i>tag</i> can be either PAPI_USR1_TLS or PAPI_USR2_TLS. The array mentioned above is managed by PAPI and allocated to each thread which has called <b>PAPI_thread_init</b>. There is no Fortran equivalent function.</p>
<p><b>Example:</b></p> 

<pre> int ret;
 RateInfo *state = NULL;
 ret = PAPI_thread_init(pthread_self);
 if (ret != PAPI_OK) handle_error(ret);
 
 // Do we have the thread specific data setup yet?
ret = PAPI_get_thr_specific(PAPI_USR1_TLS, (void *) &amp;state);
if (ret != PAPI_OK || state == NULL) {
    state = (RateInfo *) malloc(sizeof(RateInfo));
    if (state == NULL) return (PAPI_ESYS);
    memset(state, 0, sizeof(RateInfo));
    state-&gt;EventSet = PAPI_NULL;
    ret = PAPI_create_eventset(&amp;state-&gt;EventSet);
    if (ret != PAPI_OK) return (PAPI_ESYS);
    ret = PAPI_set_thr_specific(PAPI_USR1_TLS, state);
    if (ret != PAPI_OK) return (ret);
}
</pre> <p><b>See also</b></p>
<p><b>PAPI_register_thread</b> <b>PAPI_thread_init</b> <b>PAPI_thread_id</b> <b>PAPI_set_thr_specific</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
