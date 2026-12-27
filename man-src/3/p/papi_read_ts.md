---
title: "papi_read_ts(3)"
name: "papi_read_ts"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_read_ts/"
description: "PAPI_read_ts – Read hardware counters with a timestamp."
---

<p>PAPI_read_ts – Read hardware counters with a timestamp.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_read_ts(int EventSet, long long *values, long long *cycles );</p>
<p>PAPI_read_ts() copies the counters of the indicated event set into the provided array. It also places a real-time cycle timestamp into the cycles array.</p>
<p>The counters continue counting after the read.</p>
<p>PAPI_read_ts() assumes an initialized PAPI library and a properly added event set.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI Event Set as created by PAPI_create_eventset()
<br/>
<i>*values</i> -- an array to hold the counter values of the counting events
<br/>
<i>*cycles</i> -- an array to hold the timestamp values</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ENOEVST</i> The event set specified does not exist.</p>
<p><b>Examples</b></p> 

 <p><b>See also</b></p>
<p><b>PAPI_read</b></p><p><b>PAPI_accum</b></p>
<p><b>PAPI_start</b></p>
<p><b>PAPI_stop</b></p>
<p><b>PAPI_reset</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
