---
title: "papi_write(3)"
name: "papi_write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_write/"
description: "PAPI_write – Write counter values into counters."
---

<p>PAPI_write – Write counter values into counters.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>EventSet</i> an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>*values</i> an array to hold the counter values of the counting events</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_ECMP</i> PAPI_write() is not implemented for this architecture.
<br/>
<i>PAPI_ESYS</i> The EventSet is currently counting events and the component could not change the values of the running counters.</p>
<p>PAPI_write() writes the counter values provided in the array values into the event set EventSet. The virtual counters managed by the PAPI library will be set to the values provided. If the event set is running, an attempt will be made to write the values to the running counters. This operation is not permitted by all components and may result in a run-time error.</p>
<p><b>See also</b></p>
<p><b>PAPI_read</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
