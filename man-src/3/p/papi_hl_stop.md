---
title: "PAPI_hl_stop(3)"
name: "papi_hl_stop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_hl_stop/"
description: "PAPI_hl_stop – Stop a running high-level event set."
---

<p>PAPI_hl_stop – Stop a running high-level event set.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_hl_stop();</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVNT</i> -- The EventSet is not started yet.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory to complete the operation.</p>
<p><b>PAPI_hl_stop</b> stops a running high-level event set.</p>
<p>This call is optional and only necessary if the programmer wants to use the low-level API in addition to the high-level API. It should be noted that <b>PAPI_hl_stop</b> and low-level calls are not allowed inside of a marked region. Furthermore, <b>PAPI_hl_stop</b> is thread-local and therefore has to be called in the same thread as the corresponding marked region.</p>
<p><b>See also</b></p>
<p><b>PAPI_hl_region_begin</b></p><p><b>PAPI_hl_read</b></p>
<p><b>PAPI_hl_region_end</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
