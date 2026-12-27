---
title: "papi_num_events(3)"
name: "papi_num_events"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_num_events/"
description: "PAPI_num_events – Return the number of events in an event set."
---

<p>PAPI_num_events – Return the number of events in an event set.</p>
  <h2>Detailed Description</h2>
<p>PAPI_num_events() returns the number of preset and/or native events contained in an event set. The event set should be created by <b>PAPI_create_eventset</b> .</p>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_num_events(int EventSet );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI event set created by <b>PAPI_create_eventset</b>.
<br/>
<i>*count</i> -- (Fortran only) On output the variable contains the number of events in the event set</p>
<p><b>Return values</b></p>
<p><i>On</i> success, this function returns the positive number of events in the event set.
<br/>
<i>PAPI_EINVAL</i> The event count is zero; only if code is compiled with debug enabled.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.</p>
<p><b>Example</b></p> 

<pre>// Count the events in our EventSet 
printf(\&quot;%d events found in EventSet.\\n\&quot;, PAPI_num_events(EventSet));
</pre> <p><b>See also</b></p>
<p><b>PAPI_add_event</b></p><p><b>PAPI_create_eventset</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
