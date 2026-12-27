---
title: "papi_get_event_component(3)"
name: "papi_get_event_component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_event_component/"
description: "PAPI_get_event_component – return component an event belongs to"
---

<p>PAPI_get_event_component – return component an event belongs to</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOCMP</i> component does not exist</p>
<p><b>Parameters</b></p>
<p><i>EventCode</i> EventCode for which we want to know the component index</p>
<p><b>Examples:</b></p> 

<pre>int cidx,eventcode;
cidx = PAPI_get_event_component(eventcode);
</pre>
<p> <br/> PAPI_get_event_component() returns the component an event belongs to.</p> <p><b>See also</b></p>
<p><b>PAPI_get_event_info</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
