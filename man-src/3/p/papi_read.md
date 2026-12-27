---
title: "papi_read(3)"
name: "papi_read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_read/"
description: "PAPI_read – Read hardware counters from an event set."
---

<p>PAPI_read – Read hardware counters from an event set.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int <b>PAPI_read(int EventSet, long_long * values )</b>;</p>
<p>PAPI_read() copies the counters of the indicated event set into the provided array.</p>
<p>The counters continue counting after the read.</p>
<p>Note the differences between PAPI_read() and PAPI_accum(), specifically that PAPI_accum() resets the values array to zero.</p>
<p>PAPI_read() assumes an initialized PAPI library and a properly added event set.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI Event Set as created by PAPI_create_eventset()
<br/>
<i>*values</i> -- an array to hold the counter values of the counting events</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ENOEVST</i> The event set specified does not exist.</p>
<p><b>Examples</b></p> 

<pre>do_100events();
if (PAPI_read(EventSet, values) != PAPI_OK)
   handle_error(1);
// values[0] now equals 100
do_100events();
if (PAPI_accum(EventSet, values) != PAPI_OK)
   handle_error(1);
// values[0] now equals 300
values[0] = -100;
do_100events();
if (PAPI_accum(EventSet, values) != PAPI_OK)
    handle_error(1);
// values[0] now equals 0 
</pre> <p><b>See also</b></p>
<p><b>PAPI_accum</b></p><p><b>PAPI_start</b></p>
<p><b>PAPI_stop</b></p>
<p><b>PAPI_reset</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
