---
title: "papi_stop(3)"
name: "papi_stop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_stop/"
description: "PAPI_stop – Stop counting hardware events in an event set."
---

<p>PAPI_stop – Stop counting hardware events in an event set.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_stop( int EventSet, long long * values );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>values</i> -- an array to hold the counter values of the counting events</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_ENOTRUN</i> The EventSet is currently not running.</p>
<p><b>PAPI_stop</b> halts the counting of a previously defined event set and the counter values contained in that EventSet are copied into the values array Assumes an initialized PAPI library and a properly added event set.</p>
<p><b>Example:</b></p> 

<pre>int EventSet = PAPI_NULL;
long long values[2];
int ret;
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Add Total Instructions Executed to our EventSet
ret = PAPI_add_event(EventSet, PAPI_TOT_INS);
if (ret != PAPI_OK) handle_error(ret);
// Start counting
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
poorly_tuned_function();
ret = PAPI_stop(EventSet, values);
if (ret != PAPI_OK) handle_error(ret);
printf(&quot;%lld\\n&quot;,values[0]);
</pre> <p><b>See also</b></p>
<p><b>PAPI_create_eventset</b> <b>PAPI_start</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
