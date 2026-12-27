---
title: "PAPIf_hl_region_end(3)"
name: "papif_hl_region_end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papif_hl_region_end/"
description: "PAPIf_hl_region_end – Reads and stores hardware events at the end of an instrumented code region."
---

<p>PAPIf_hl_region_end – Reads and stores hardware events at the end of an instrumented code region.</p>
  <h2>Detailed Description</h2>
<p><b>Fortran Prototype:</b></p>
<p>#include 'fpapi.h'
<br/>
<b>PAPIf_hl_region_end( C_STRING region, C_INT check )</b></p>
<p><b>Parameters</b></p>
<p><i>region</i> -- a unique region name corresponding to <b>PAPIf_hl_region_begin</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_ENOTRUN</i> -- EventSet is currently not running or could not determined.
<br/>
<i>PAPI_ESYS</i> -- A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_EMISC</i> -- PAPI has been deactivated due to previous erros.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory.</p>
<p><b>PAPIf_hl_region_end</b> reads hardware events and stores the difference to the values from <b>PAPIf_hl_region_begin</b> at the end of an instrumented code region. Assumes that <b>PAPIf_hl_region_begin</b> was called before. Note that an output is automatically generated when your application terminates.</p>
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
end if</pre>
<p><b>See also</b></p>
<p><b>PAPI_hl_region_end</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
