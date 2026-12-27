---
title: "papi_get_shared_lib_info(3)"
name: "papi_get_shared_lib_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_shared_lib_info/"
description: "PAPI_get_shared_lib_info – Get address info about the shared libraries used by the process."
---

<p>PAPI_get_shared_lib_info – Get address info about the shared libraries used by the process.</p>
  <h2>Detailed Description</h2>
<p>In C, this function returns a pointer to a structure containing information about the shared library used by the program. There is no Fortran equivalent call.</p>
<p><b>Note</b></p>
<p>This data will be incorporated into the <b>PAPI_get_executable_info</b> call in the future. <b>PAPI_get_shared_lib_info</b> will be deprecated and should be used with caution.</p>
<p><b>See also</b></p>
<p><b>PAPI_shlib_info_t</b></p><p><b>PAPI_get_hardware_info</b></p>
<p><b>PAPI_get_executable_info</b></p>
<p><b>PAPI_get_dmem_info</b></p>
<p><b>PAPI_get_opt</b> <b>PAPI_library_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
