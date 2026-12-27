---
title: "PAPIf_hl_stop(3)"
name: "papif_hl_stop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papif_hl_stop/"
description: "PAPIf_hl_stop – Stop a running high-level event set."
---

<p>PAPIf_hl_stop – Stop a running high-level event set.</p>
  <h2>Detailed Description</h2>
<p><b>Fortran Prototype:</b></p>
<p>#include 'fpapi.h'
<br/>
<b>PAPIf_hl_stop( C_INT check )</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVNT</i> -- The EventSet is not started yet.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory to complete the operation.</p>
<p><b>PAPIf_hl_stop</b> stops a running high-level event set.</p>
<p>This call is optional and only necessary if the programmer wants to use the low-level API in addition to the high-level API. It should be noted that <b>PAPIf_hl_stop</b> and low-level calls are not allowed inside of a marked region. Furthermore, <b>PAPIf_hl_stop</b> is thread-local and therefore has to be called in the same thread as the corresponding marked region.</p>
<p><b>Example:</b></p>  
<pre>integer retval
call PAPIf_hl_region_begin(&quot;computation&quot;, retval)
if ( retval .NE. PAPI_OK ) then
    write (*,*) &quot;PAPIf_hl_region_begin failed!&quot;
end if
!do some computation here
call PAPIf_hl_region_end(&quot;computation&quot;, retval)
if ( retval .NE. PAPI_OK ) then
    write (*,*) &quot;PAPIf_hl_region_end failed!&quot;
end if
call PAPIf_hl_stop(retval)
if ( retval .NE. PAPI_OK ) then
    write (*,*) &quot;PAPIf_hl_stop failed!&quot;
end if</pre>
<p><b>See also</b></p>
<p><b>PAPI_hl_stop</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
