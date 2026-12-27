---
title: "papi_get_component_index(3)"
name: "papi_get_component_index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_component_index/"
description: "PAPI_get_component_index – returns the component index for the named component"
---

<p>PAPI_get_component_index – returns the component index for the named component</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOCMP</i> component does not exist</p>
<p><b>Parameters</b></p>
<p><i>name</i> name of component to find index for</p>
<p><b>Examples:</b></p> 

<pre>int cidx;
cidx = PAPI_get_component_index(&quot;cuda&quot;);
if (cidx==PAPI_OK) {
           printf(&quot;The CUDA component is cidx %d\n&quot;,cidx);
        }
</pre>
<p> <br/> PAPI_get_component_index() returns the component index of the named component. This is useful for finding out if a specified component exists.</p> <p><b>See also</b></p>
<p><b>PAPI_get_event_component</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
