---
title: "papi_state(3)"
name: "papi_state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_state/"
description: "PAPI_state – Return the counting state of an EventSet."
---

<p>PAPI_state – Return the counting state of an EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_state( int EventSet, int * status );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>status</i> -- an integer containing a boolean combination of one or more of the following nonzero constants as defined in the PAPI header file <b>papi.h</b>:</p><ul> <li>PAPI_STOPPED -- EventSet is stopped</li> <li>PAPI_RUNNING -- EventSet is running</li> <li>PAPI_PAUSED -- EventSet temporarily disabled by the library</li> <li>PAPI_NOT_INIT -- EventSet defined, but not initialized</li> <li>PAPI_OVERFLOWING -- EventSet has overflowing enabled</li> <li>PAPI_PROFILING -- EventSet has profiling enabled</li> <li>PAPI_MULTIPLEXING -- EventSet has multiplexing enabled</li> <li>PAPI_ACCUMULATING -- reserved for future use</li> <li>PAPI_HWPROFILING -- reserved for future use  </li>
</ul> <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.</p> <p>PAPI_state() returns the counting state of the specified event set.</p>

<p><b>Example:</b></p> 

<pre>int EventSet = PAPI_NULL;
int status = 0;
int ret;
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Add Total Instructions Executed to our EventSet
ret = PAPI_add_event(EventSet, PAPI_TOT_INS);
if (ret != PAPI_OK) handle_error(ret);
// Start counting
ret = PAPI_state(EventSet, &amp;status);
if (ret != PAPI_OK) handle_error(ret);
printf(&quot;State is now %d\n&quot;,status);
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
ret = PAPI_state(EventSet, &amp;status);
if (ret != PAPI_OK) handle_error(ret);
printf(&quot;State is now %d\n&quot;,status);
</pre> <p><b>See also</b></p>
<p><b>PAPI_stop</b> <b>PAPI_start</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
