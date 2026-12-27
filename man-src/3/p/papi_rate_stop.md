---
title: "PAPI_rate_stop(3)"
name: "papi_rate_stop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_rate_stop/"
description: "PAPI_rate_stop – Stop a running event set of a rate function."
---

<p>PAPI_rate_stop – Stop a running event set of a rate function.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_rate_stop();</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVNT</i> -- The EventSet is not started yet.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory to complete the operation.</p>
<p><b>PAPI_rate_stop</b> stops a running event set of a rate function.</p>
<p><b>See also</b></p>
<p>PAPI_flips_rate()</p><p>PAPI_flops_rate()</p>
<p>PAPI_ipc()</p>
<p>PAPI_epc()</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
