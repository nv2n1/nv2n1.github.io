---
title: "papi_disable_component(3)"
name: "papi_disable_component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_disable_component/"
description: "PAPI_disable_component – disables the specified component"
---

<p>PAPI_disable_component – disables the specified component</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOCMP</i> component does not exist
<br/>
<i>ENOINIT</i> cannot disable as PAPI has already been initialized</p>
<p><b>Parameters</b></p>
<p><i>cidx</i> component index of component to be disabled</p>
<p><b>Examples:</b></p> 

<pre>int cidx, result;
cidx = PAPI_get_component_index(&quot;example&quot;);
if (cidx&gt;=0) {
   result = PAPI_disable_component(cidx);
   if (result==PAPI_OK)
      printf(&quot;The example component is disabled\n&quot;);
}
// ... 
PAPI_library_init();
</pre>
<p> <br/> PAPI_disable_component() allows the user to disable components before PAPI_library_init() time. This is useful if the user knows they do not wish to use events from that component and want to reduce the PAPI library overhead.</p> <p>PAPI_disable_component() must be called before PAPI_library_init().</p>
<p><b>See also</b></p>
<p><b>PAPI_get_event_component</b></p><p><b>PAPI_library_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
