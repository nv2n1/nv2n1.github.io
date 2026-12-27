---
title: "papi_reset(3)"
name: "papi_reset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_reset/"
description: "PAPI_reset – Reset the hardware event counts in an event set."
---

<p>PAPI_reset – Reset the hardware event counts in an event set.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_reset( int EventSet );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.</p>
<p>PAPI_reset() zeroes the values of the counters contained in EventSet. This call assumes an initialized PAPI library and a properly added event set</p>
<p><b>Example:</b></p> 

<pre>int EventSet = PAPI_NULL;
int Events[] = {PAPI_TOT_INS, PAPI_FP_OPS};
int ret;
 
// Create an empty EventSet
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Add two events to our EventSet
ret = PAPI_add_events(EventSet, Events, 2);
if (ret != PAPI_OK) handle_error(ret);
// Start counting
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Stop counting, ignore values
ret = PAPI_stop(EventSet, NULL);
if (ret != PAPI_OK) handle_error(ret);
// reset the counters in this EventSet
ret = PAPI_reset(EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_create_eventset</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
