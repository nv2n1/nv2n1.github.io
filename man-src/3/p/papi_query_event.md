---
title: "papi_query_event(3)"
name: "papi_query_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_query_event/"
description: "PAPI_query_event – Query if PAPI event exists."
---

<p>PAPI_query_event – Query if PAPI event exists.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_query_event(int EventCode);</p>
<p>PAPI_query_event() asks the PAPI library if the PAPI Preset event can be counted on this architecture. If the event CAN be counted, the function returns PAPI_OK. If the event CANNOT be counted, the function returns an error code. This function also can be used to check the syntax of native and user events.</p>
<p><b>Parameters</b></p>
<p><i>EventCode</i> -- a defined event such as PAPI_TOT_INS.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOEVNT</i> The PAPI preset is not available on the underlying hardware.</p>
<p><b>Examples</b></p> 

<pre>int retval;
// Initialize the library
retval = PAPI_library_init(PAPI_VER_CURRENT);
if (retval != PAPI_VER_CURRENT) {
  fprintf(stderr,\&quot;PAPI library init error!\\n\&quot;);
  exit(1); 
}
if (PAPI_query_event(PAPI_TOT_INS) != PAPI_OK) {
  fprintf(stderr,\&quot;No instruction counter? How lame.\\n\&quot;);
  exit(1);
}
</pre> <p><b>See also</b></p>
<p><b>PAPI_remove_event</b></p><p><b>PAPI_remove_events</b></p>
<p>PAPI_presets</p>
<p>PAPI_native</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
