---
title: "papif_get_exe_info(3)"
name: "papif_get_exe_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papif_get_exe_info/"
description: "PAPIF_get_exe_info – get information about the dynamic memory usage of the current program"
---

<p>PAPIF_get_exe_info – get information about the dynamic memory usage of the current program</p>
  <h2>Detailed Description</h2>
<p><b>Fortran Interface:</b></p>
<p>#include 'fpapi.h'
<br/>
<b>PAPIF_get_exe_info</b>( C_STRING fullname, C_STRING name,
<br/> C_LONG_LONG text_start, C_LONG_LONG text_end,
<br/> C_LONG_LONG data_start, C_LONG_LONG data_end,
<br/> C_LONG_LONG bss_start, C_LONG_LONG bss_end, C_INT check )</p>
<p><b>See also</b></p>
<p><b>PAPI_get_executable_info</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
