---
title: "papi_disable_component_by_name(3)"
name: "papi_disable_component_by_name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_disable_component_by_name/"
description: "PAPI_disable_component_by_name – disables the named component"
---

<p>PAPI_disable_component_by_name – disables the named component</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>ENOCMP</i> component does not exist
<br/>
<i>ENOINIT</i> unable to disable the component, the library has already been initialized</p>
<p><b>Parameters</b></p>
<p><i>component_name</i> name of the component to disable.</p>
<p><b>Example:</b></p> 

<pre>int result;
result = PAPI_disable_component_by_name(&quot;example&quot;);
if (result==PAPI_OK)
    printf(&quot;component \&quot;example\&quot; has been disabled\n&quot;);
//...
PAPI_library_init(PAPI_VER_CURRENT);
</pre>
<p> <br/> PAPI_disable_component_by_name() allows the user to disable a component before PAPI_library_init() time. This is useful if the user knows they do not with to use events from that component and want to reduce the PAPI library overhead.</p> <p>PAPI_disable_component_by_name() must be called before PAPI_library_init().</p>
<p><b>See also</b></p>
<p><b>PAPI_library_init</b></p><p><b>PAPI_disable_component</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
