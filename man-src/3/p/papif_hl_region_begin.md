---
title: "PAPIf_hl_region_begin(3)"
name: "papif_hl_region_begin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papif_hl_region_begin/"
description: "PAPIf_hl_region_begin – Reads and stores hardware events at the beginning of an instrumented code region."
---

<p>PAPIf_hl_region_begin – Reads and stores hardware events at the beginning of an instrumented code region.</p>
  <h2>Detailed Description</h2>
<p><b>Fortran Prototype:</b></p>
<p>#include 'fpapi.h'
<br/>
<b>PAPIf_hl_region_begin( C_STRING region, C_INT check )</b></p>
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
<p><b>PAPIf_hl_region_begin</b> reads hardware events and stores them internally at the beginning of an instrumented code region. If not specified via environment variable PAPI_EVENTS, default events are used. The first call sets all counters implicitly to zero and starts counting. Note that if PAPI_EVENTS is not set or cannot be interpreted, default hardware events are recorded.</p>
<p><b>Example:</b></p>  
<pre>export PAPI_EVENTS=&quot;PAPI_TOT_INS,PAPI_TOT_CYC&quot;</pre>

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
<p><b>PAPI_hl_region_begin</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
