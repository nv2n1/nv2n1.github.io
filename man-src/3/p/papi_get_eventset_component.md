---
title: "papi_get_eventset_component(3)"
name: "papi_get_eventset_component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_eventset_component/"
description: "PAPI_get_eventset_component – return index for component an eventset is assigned to"
---

<p>PAPI_get_eventset_component – return index for component an eventset is assigned to</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVST</i> eventset does not exist
<br/>
<i>PAPI_ENOCMP</i> component is invalid or does not exist
<br/>
<i>positive</i> value valid component index</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> EventSet for which we want to know the component index</p>
<p><b>Examples:</b></p> 

<pre>int cidx,eventcode;
cidx = PAPI_get_eventset_component(eventset);
</pre>
<p> <br/> PAPI_get_eventset_component() returns the component an event belongs to.</p> <p><b>See also</b></p>
<p><b>PAPI_get_event_component</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
