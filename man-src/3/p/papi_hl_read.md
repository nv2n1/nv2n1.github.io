---
title: "PAPI_hl_read(3)"
name: "papi_hl_read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_hl_read/"
description: "PAPI_hl_read – Read performance events inside of a region and store the difference to the corresponding beginning of the region."
---

<p>PAPI_hl_read – Read performance events inside of a region and store the difference to the corresponding beginning of the region.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_hl_read( const char* region );</p>
<p><b>Parameters</b></p>
<p><i>region</i> -- a unique region name corresponding to <b>PAPI_hl_region_begin</b></p>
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
<p><b>PAPI_hl_read</b> reads performance events inside of a region and stores the difference to the corresponding beginning of the region.</p>
<p>Assumes that <b>PAPI_hl_region_begin</b> was called before.</p>
<p><b>Example:</b></p>  
<pre>int retval;
retval = PAPI_hl_region_begin(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);
 //Do some computation here
retval = PAPI_hl_read(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);
 //Do some computation here
retval = PAPI_hl_region_end(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);</pre>
<p><b>See also</b></p>
<p><b>PAPI_hl_region_begin</b></p><p><b>PAPI_hl_region_end</b></p>
<p><b>PAPI_hl_stop</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
