---
title: "papi_list_events(3)"
name: "papi_list_events"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_list_events/"
description: "PAPI_list_events – list the events in an event set"
---

<p>PAPI_list_events – list the events in an event set</p>
  <h2>Detailed Description</h2>
<p>List the events in an event set.</p>
<p>PAPI_list_events() returns an array of events and a count of the total number of events in an event set. This call assumes an initialized PAPI library and a successfully created event set.</p>
<p><b>C Interface</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_list_events(int EventSet, int *Events, int *number);</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> An integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>*Events</i> A pointer to a preallocated array of codes for events, such as PAPI_INT_INS. No more than *number codes will be stored into the array.
<br/>
<i>*number</i> On input, the size of the Events array, or maximum number of event codes to be returned. A value of 0 can be used to probe an event set. On output, the number of events actually in the event set. This value may be greater than the actually stored number of event codes.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i>
<br/>
<i>PAPI_ENOEVST</i></p>
<p><b>Examples:</b></p> 

<pre>if (PAPI_event_name_to_code(&quot;PAPI_TOT_INS&quot;,&amp;EventCode) != PAPI_OK)
exit(1);
if (PAPI_add_event(EventSet, EventCode) != PAPI_OK)
exit(1);
Convert a second event name to an event code 
if (PAPI_event_name_to_code(&quot;PAPI_L1_LDM&quot;,&amp;EventCode) != PAPI_OK)
exit(1);
if (PAPI_add_event(EventSet, EventCode) != PAPI_OK)
exit(1);
number = 0;
if(PAPI_list_events(EventSet, NULL, &amp;number))
exit(1);
if(number != 2)
exit(1);
if(PAPI_list_events(EventSet, Events, &amp;number))
exit(1);
</pre> <p><b>See also</b></p>
<p><b>PAPI_event_code_to_name</b></p><p><b>PAPI_event_name_to_code</b></p>
<p><b>PAPI_add_event</b></p>
<p><b>PAPI_create_eventset</b></p> <p><b>Fortran Interface:</b></p>
<p>#include 'fpapi.h'
<br/> <b>PAPI_list_events( C_INT EventSet, C_INT(*) Events, C_INT number, C_INT check )</b></p>
<p><b>See also</b></p>
<p><b>PAPI_list_events</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
