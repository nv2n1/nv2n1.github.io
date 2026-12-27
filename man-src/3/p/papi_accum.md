---
title: "papi_accum(3)"
name: "papi_accum"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_accum/"
description: "PAPI_accum – Accumulate and reset counters in an EventSet."
---

<p>PAPI_accum – Accumulate and reset counters in an EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int <b>PAPI_accum( int EventSet, long_long * values )</b>;</p>
<p>These calls assume an initialized PAPI library and a properly added event set. <b>PAPI_accum</b> adds the counters of the indicated event set into the array values. The counters are zeroed and continue counting after the operation. Note the differences between <b>PAPI_read</b> and <b>PAPI_accum</b>, specifically that <b>PAPI_accum</b> resets the values array to zero.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> an integer handle for a PAPI Event Set as created by <b>PAPI_create_eventset</b>
<br/>
<i>*values</i> an array to hold the counter values of the counting events</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_ENOEVST</i> The event set specified does not exist.</p>
<p><b>Examples:</b></p> 

<pre>do_100events( );
if ( PAPI_read( EventSet, values) != PAPI_OK )
handle_error( 1 );
// values[0] now equals 100
do_100events( );
if (PAPI_accum( EventSet, values ) != PAPI_OK )
handle_error( 1 );
// values[0] now equals 200
values[0] = -100;
do_100events( );
if (PAPI_accum( EventSet, values ) != PAPI_OK )
handle_error( 1 );
// values[0] now equals 0
</pre> <p><b>See also</b></p>
<p><b>PAPIF_accum</b></p><p><b>PAPI_start</b></p>
<p><b>PAPI_set_opt</b></p>
<p><b>PAPI_reset</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
