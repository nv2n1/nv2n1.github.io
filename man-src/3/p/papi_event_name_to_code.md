---
title: "papi_event_name_to_code(3)"
name: "papi_event_name_to_code"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_event_name_to_code/"
description: "PAPI_event_name_to_code – Convert a name to a numeric hardware event code."
---

<p>PAPI_event_name_to_code – Convert a name to a numeric hardware event code.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_event_name_to_code( const char * EventName, int * EventCode );</p>
<p><b>PAPI_event_name_to_code</b> is used to translate an ASCII PAPI event name into an integer PAPI event code.</p>
<p><b>Parameters</b></p>
<p><i>*EventCode</i> The numeric code for the event.
<br/>
<i>*EventName</i> A string containing the event name as listed in PAPI_presets or discussed in PAPI_native.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOTPRESET</i> The hardware event specified is not a valid PAPI preset.
<br/>
<i>PAPI_ENOINIT</i> The PAPI library has not been initialized.
<br/>
<i>PAPI_ENOEVNT</i> The hardware event is not available on the underlying hardware.</p>
<p><b>Examples:</b></p> 

<pre>int EventCode, EventSet = PAPI_NULL;
// Convert to integer
if ( PAPI_event_name_to_code( &quot;PAPI_TOT_INS&quot;, &amp;EventCode ) != PAPI_OK )
handle_error( 1 );
// Create the EventSet
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
// Add Total Instructions Executed to our EventSet
if ( PAPI_add_event( EventSet, EventCode ) != PAPI_OK )
handle_error( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_event_code_to_name</b></p><p><b>PAPI_remove_event</b></p>
<p><b>PAPI_get_event_info</b></p>
<p><b>PAPI_enum_event</b></p>
<p><b>PAPI_add_event</b></p>
<p><b>PAPI_add_named_event</b></p>
<p>PAPI_presets</p>
<p>PAPI_native</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
