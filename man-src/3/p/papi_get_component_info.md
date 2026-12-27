---
title: "papi_get_component_info(3)"
name: "papi_get_component_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_component_info/"
description: "PAPI_get_component_info – get information about a specific software component"
---

<p>PAPI_get_component_info – get information about a specific software component</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>cidx</i> Component index</p>
<p>This function returns a pointer to a structure containing detailed information about a specific software component in the PAPI library. This includes versioning information, preset and native event information, and more. For full details, see <b>PAPI_component_info_t</b>.</p>
<p><b>Examples:</b></p> 

<pre>const PAPI_component_info_t *cmpinfo = NULL;
if (PAPI_library_init(PAPI_VER_CURRENT) != PAPI_VER_CURRENT)
exit(1);
if ((cmpinfo = PAPI_get_component_info(0)) == NULL)
exit(1);
printf(&quot;This component supports %d Preset Events and %d Native events.\n&quot;,
cmpinfo-&gt;num_preset_events, cmpinfo-&gt;num_native_events);
</pre> <p><b>See also</b></p>
<p><b>PAPI_get_executable_info</b></p><p><b>PAPI_get_hardware_info</b></p>
<p><b>PAPI_get_dmem_info</b></p>
<p><b>PAPI_get_opt</b></p>
<p><b>PAPI_component_info_t</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
