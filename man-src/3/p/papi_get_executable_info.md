---
title: "papi_get_executable_info(3)"
name: "papi_get_executable_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_executable_info/"
description: "PAPI_get_executable_info – Get the executable's address space info."
---

<p>PAPI_get_executable_info – Get the executable's address space info.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
const <b>PAPI_exe_info_t</b> *PAPI_get_executable_info( void );</p>
<p>This function returns a pointer to a structure containing information about the current program.</p>
<p><b>Parameters</b></p>
<p><i>fullname</i> Fully qualified path + filename of the executable.
<br/>
<i>name</i> Filename of the executable with no path information.
<br/>
<i>text_start,text_end</i> Start and End addresses of program text segment.
<br/>
<i>data_start,data_end</i> Start and End addresses of program data segment.
<br/>
<i>bss_start,bss_end</i> Start and End addresses of program bss segment.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.</p>
<p><b>Examples:</b></p> 

<pre>const PAPI_exe_info_t *prginfo = NULL;
if ( ( prginfo = PAPI_get_executable_info( ) ) == NULL )
exit( 1 );
printf( &quot;Path+Program: %s\n&quot;, exeinfo-&gt;fullname );
printf( &quot;Program: %s\n&quot;, exeinfo-&gt;address_info.name );
printf( &quot;Text start: %p, Text end: %p\n&quot;, exeinfo-&gt;address_info.text_start, exeinfo-&gt;address_info.text_end) ;
printf( &quot;Data start: %p, Data end: %p\n&quot;, exeinfo-&gt;address_info.data_start, exeinfo-&gt;address_info.data_end );
printf( &quot;Bss start: %p, Bss end: %p\n&quot;, exeinfo-&gt;address_info.bss_start, exeinfo-&gt;address_info.bss_end );
</pre> <p><b>See also</b></p>
<p><b>PAPI_get_opt</b></p><p><b>PAPI_get_hardware_info</b></p>
<p><b>PAPI_exe_info_t</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
