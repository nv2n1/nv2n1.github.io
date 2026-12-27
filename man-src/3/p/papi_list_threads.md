---
title: "papi_list_threads(3)"
name: "papi_list_threads"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_list_threads/"
description: "PAPI_list_threads – List the registered thread ids."
---

<p>PAPI_list_threads – List the registered thread ids.</p>
  <h2>Detailed Description</h2>
<p>PAPI_list_threads() returns to the caller a list of all thread IDs known to PAPI.</p>
<p>This call assumes an initialized PAPI library.</p>
<p><b>C Interface</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_list_threads(PAPI_thread_id_t *tids, int * number );</p>
<p><b>Parameters</b></p>
<p><i>*tids</i> -- A pointer to a preallocated array. This may be NULL to only return a count of threads. No more than *number codes will be stored in the array.
<br/>
<i>*number</i> -- An input and output parameter.
<br/> Input specifies the number of allocated elements in *tids (if non-NULL) and output specifies the number of threads.</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i> The call returned successfully.
<br/>
<i>PAPI_EINVAL</i> *number has an improper value</p>
<p><b>See also</b></p>
<p><b>PAPI_get_thr_specific</b></p><p><b>PAPI_set_thr_specific</b></p>
<p><b>PAPI_register_thread</b></p>
<p><b>PAPI_unregister_thread</b></p>
<p><b>PAPI_thread_init</b> <b>PAPI_thread_id</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
