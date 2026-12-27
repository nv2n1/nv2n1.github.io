---
title: "papi_unlock(3)"
name: "papi_unlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_unlock/"
description: "PAPI_unlock – Unlock one of the mutex variables defined in papi.h."
---

<p>PAPI_unlock – Unlock one of the mutex variables defined in <b>papi.h</b>.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>lck</i> an integer value specifying one of the two user locks: PAPI_USR1_LOCK or PAPI_USR2_LOCK</p>
<p>PAPI_unlock() unlocks the mutex acquired by a call to <b>PAPI_lock</b> .</p>
<p><b>See also</b></p>
<p><b>PAPI_thread_init</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
