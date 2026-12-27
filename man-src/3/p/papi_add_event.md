---
title: "papi_add_event(3)"
name: "papi_add_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_add_event/"
description: "PAPI_add_event – add PAPI preset or native hardware event to an event set"
---

<p>PAPI_add_event – add PAPI preset or native hardware event to an event set</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_add_event( int EventSet, int EventCode );</p>
<p><b>PAPI_add_event</b> adds one event to a PAPI Event Set. <br/> A hardware event can be either a PAPI preset or a native hardware event code. For a list of PAPI preset events, see PAPI_presets or run the avail test case in the PAPI distribution. PAPI presets can be passed to <b>PAPI_query_event</b> to see if they exist on the underlying architecture. For a list of native events available on current platform, run the papi_native_avail utility in the PAPI distribution. For the encoding of native events, see <b>PAPI_event_name_to_code</b> to learn how to generate native code for the supported native event on the underlying architecture.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> An integer handle for a PAPI Event Set as created by <b>PAPI_create_eventset</b>.
<br/>
<i>EventCode</i> A defined event such as PAPI_TOT_INS.</p>
<p><b>Return values</b></p>
<p><i>Positive-Integer</i> The number of consecutive elements that succeeded before the error.
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.
<br/>
<i>PAPI_ENOEVST</i> The event set specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The event set is currently counting events.
<br/>
<i>PAPI_ECNFLCT</i> The underlying counter hardware can not count this event and other events in the event set simultaneously.
<br/>
<i>PAPI_ENOEVNT</i> The PAPI preset is not available on the underlying hardware.
<br/>
<i>PAPI_EBUG</i> Internal error, please send mail to the developers.
<br/>
<i>PAPI_EMULPASS</i> Event exists, but cannot be counted due to multiple passes required by hardware.</p>
<p><b>Examples:</b></p> 

<pre>int EventSet = PAPI_NULL;
unsigned int native = 0x0;
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
// Add Total Instructions Executed to our EventSet
if ( PAPI_add_event( EventSet, PAPI_TOT_INS ) != PAPI_OK )
handle_error( 1 );
// Add native event PM_CYC to EventSet
if ( PAPI_event_name_to_code( &quot;PM_CYC&quot;, &amp;native ) != PAPI_OK )
handle_error( 1 );
if ( PAPI_add_event( EventSet, native ) != PAPI_OK )
handle_error( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_cleanup_eventset</b>
<br/>
<b>PAPI_destroy_eventset</b>
<br/>
<b>PAPI_event_code_to_name</b>
<br/>
<b>PAPI_remove_events</b>
<br/>
<b>PAPI_query_event</b>
<br/>
PAPI_presets
<br/>
PAPI_native
<br/>
<b>PAPI_remove_event</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
