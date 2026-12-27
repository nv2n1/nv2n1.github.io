---
title: "papi_get_dmem_info(3)"
name: "papi_get_dmem_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_dmem_info/"
description: "PAPI_get_dmem_info – Get information about the dynamic memory usage of the current program."
---

<p>PAPI_get_dmem_info – Get information about the dynamic memory usage of the current program.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_get_dmem_info( PAPI_dmem_info_t *dest );</p>
<p><b>Parameters</b></p>
<p><i>dest</i> structure to be filled in <b>PAPI_dmem_info_t</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_ECMP</i> The function is not implemented for the current component.
<br/>
<i>PAPI_EINVAL</i> Any value in the structure or array may be undefined as indicated by this error value.
<br/>
<i>PAPI_SYS</i> A system error occurred.</p>
<p><b>Note</b></p>
<p>This function is only implemented for the Linux operating system. This function takes a pointer to a <b>PAPI_dmem_info_t</b> structure and returns with the structure fields filled in. A value of PAPI_EINVAL in any field indicates an undefined parameter.</p>
<p><b>See also</b></p>
<p><b>PAPI_get_executable_info</b> <b>PAPI_get_hardware_info</b> <b>PAPI_get_opt</b> <b>PAPI_library_init</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
