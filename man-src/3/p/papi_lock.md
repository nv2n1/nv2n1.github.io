---
title: "papi_lock(3)"
name: "papi_lock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_lock/"
description: "PAPI_lock – Lock one of two mutex variables defined in papi.h."
---

<p>PAPI_lock – Lock one of two mutex variables defined in <b>papi.h</b>.</p>
  <h2>Detailed Description</h2>
<p>PAPI_lock() grabs access to one of the two PAPI mutex variables. This function is provided to the user to have a platform independent call to a (hopefully) efficiently implemented mutex.</p>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
void PAPI_lock(int lock);</p>
<p><b>Parameters</b></p>
<p><i>lock</i> -- an integer value specifying one of the two user locks: PAPI_USR1_LOCK or PAPI_USR2_LOCK</p>
<p><b>Returns</b></p>
<p>There is no return value for this call. Upon return from <b>PAPI_lock</b> the current thread has acquired exclusive access to the specified PAPI mutex.</p>
<p><b>See also</b></p>
<p><b>PAPI_unlock</b></p><p><b>PAPI_thread_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
