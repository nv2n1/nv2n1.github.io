---
title: "PAPI_hl_region_begin(3)"
name: "papi_hl_region_begin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_hl_region_begin/"
description: "PAPI_hl_region_begin – Read performance events at the beginning of a region."
---

<p>PAPI_hl_region_begin – Read performance events at the beginning of a region.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_hl_region_begin( const char* region );</p>
<p><b>Parameters</b></p>
<p><i>region</i> -- a unique region name</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_ENOTRUN</i> -- EventSet is currently not running or could not determined.
<br/>
<i>PAPI_ESYS</i> -- A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_EMISC</i> -- PAPI has been deactivated due to previous errors.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory.</p>
<p><b>PAPI_hl_region_begin</b> reads performance events and stores them internally at the beginning of an instrumented code region. If not specified via the environment variable PAPI_EVENTS, default events are used. The first call sets all counters implicitly to zero and starts counting. Note that if PAPI_EVENTS is not set or cannot be interpreted, default performance events are recorded.</p>
<p><b>Example:</b></p>  
<pre>export PAPI_EVENTS=&quot;PAPI_TOT_INS,PAPI_TOT_CYC&quot;</pre>

<pre>int retval;
retval = PAPI_hl_region_begin(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);
 //Do some computation here
retval = PAPI_hl_region_end(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);</pre>
<p><b>See also</b></p>
<p><b>PAPI_hl_read</b></p><p><b>PAPI_hl_region_end</b></p>
<p><b>PAPI_hl_stop</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
