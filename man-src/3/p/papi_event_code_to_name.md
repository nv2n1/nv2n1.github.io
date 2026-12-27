---
title: "papi_event_code_to_name(3)"
name: "papi_event_code_to_name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_event_code_to_name/"
description: "PAPI_event_code_to_name – Convert a numeric hardware event code to a name."
---

<p>PAPI_event_code_to_name – Convert a numeric hardware event code to a name.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_event_code_to_name( int EventCode, char * EventName );</p>
<p><b>PAPI_event_code_to_name</b> is used to translate a 32-bit integer PAPI event code into an ASCII PAPI event name. Either Preset event codes or Native event codes can be passed to this routine. Native event codes and names differ from platform to platform.</p>
<p><b>Parameters</b></p>
<p><i>EventCode</i> The numeric code for the event.
<br/>
<i>*EventName</i> A string containing the event name as listed in PAPI_presets or discussed in PAPI_native.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOTPRESET</i> The hardware event specified is not a valid PAPI preset.
<br/>
<i>PAPI_ENOEVNT</i> The hardware event is not available on the underlying hardware.</p>
<p><b>Examples:</b></p> 

<pre>int EventCode, EventSet = PAPI_NULL;
int Event, number;
char EventCodeStr[PAPI_MAX_STR_LEN];
// Create the EventSet
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
// Add Total Instructions Executed to our EventSet
if ( PAPI_add_event( EventSet, PAPI_TOT_INS ) != PAPI_OK )
handle_error( 1 );
number = 1;
if ( PAPI_list_events( EventSet, &amp;Event, &amp;number ) != PAPI_OK )
handle_error(1);
// Convert integer code to name string
if ( PAPI_event_code_to_name( Event, EventCodeStr ) != PAPI_OK )
handle_error( 1 );
printf( &quot;Event Name: %s\n&quot;, EventCodeStr );
</pre> <p><b>See also</b></p>
<p><b>PAPI_event_name_to_code</b></p><p><b>PAPI_remove_event</b></p>
<p><b>PAPI_get_event_info</b></p>
<p><b>PAPI_enum_event</b></p>
<p><b>PAPI_add_event</b></p>
<p>PAPI_presets</p>
<p>PAPI_native</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
