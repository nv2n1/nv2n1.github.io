---
title: "papi_remove_named_event(3)"
name: "papi_remove_named_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_remove_named_event/"
description: "PAPI_remove_named_event – removes a named hardware event from a PAPI event set."
---

<p>PAPI_remove_named_event – removes a named hardware event from a PAPI event set.</p>
  <h2>Detailed Description</h2>
<p>A hardware event can be either a PAPI Preset or a native hardware event code. For a list of PAPI preset events, see PAPI_presets or run the papi_avail utility in the PAPI distribution. PAPI Presets can be passed to <b>PAPI_query_event</b> to see if they exist on the underlying architecture. For a list of native events available on the current platform, run papi_native_avail in the PAPI distribution.</p>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_remove_named_event( int EventSet, const char *EventName );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> -- an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>EventName</i> -- a defined event such as PAPI_TOT_INS or a native event.</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i> Everything worked.
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOINIT</i> The PAPI library has not been initialized.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The EventSet is currently counting events.
<br/>
<i>PAPI_ECNFLCT</i> The underlying counter hardware can not count this event and other events in the EventSet simultaneously.
<br/>
<i>PAPI_ENOEVNT</i> The PAPI preset is not available on the underlying hardware.</p>
<p><b>Example:</b></p> 

<pre>char EventName = &quot;PAPI_TOT_INS&quot;;
int EventSet = PAPI_NULL;
int ret;
// Create an empty EventSet
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Add Total Instructions Executed to our EventSet
ret = PAPI_add_named_event(EventSet, EventName);
if (ret != PAPI_OK) handle_error(ret);
// Start counting
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Stop counting, ignore values
ret = PAPI_stop(EventSet, NULL);
if (ret != PAPI_OK) handle_error(ret);
// Remove event
ret = PAPI_remove_named_event(EventSet, EventName);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_remove_event</b>
<br/>
<b>PAPI_query_named_event</b>
<br/>
<b>PAPI_add_named_event</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
