---
title: "papi_get_hardware_info(3)"
name: "papi_get_hardware_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_hardware_info/"
description: "PAPI_get_hardware_info – get information about the system hardware"
---

<p>PAPI_get_hardware_info – get information about the system hardware</p>
  <h2>Detailed Description</h2>
<p>In C, this function returns a pointer to a structure containing information about the hardware on which the program runs. In Fortran, the values of the structure are returned explicitly.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.</p>
<p><b>Note</b></p>
<p>The C structure contains detailed information about cache and TLB sizes. This information is not available from Fortran.</p>
<p><b>Examples:</b></p> 

<pre>const PAPI_hw_info_t *hwinfo = NULL;
if (PAPI_library_init(PAPI_VER_CURRENT) != PAPI_VER_CURRENT)    
exit(1);
if ((hwinfo = PAPI_get_hardware_info()) == NULL)
exit(1);
printf(&quot;%d CPUs at %f Mhz.\en&quot;,hwinfo-&gt;totalcpus,hwinfo-&gt;mhz);
</pre> <p><b>See also</b></p>
<p><b>PAPI_hw_info_t</b></p><p><b>PAPI_get_executable_info</b>, <b>PAPI_get_opt</b>, <b>PAPI_get_dmem_info</b>, <b>PAPI_library_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
