---
title: "papi_create_eventset(3)"
name: "papi_create_eventset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_create_eventset/"
description: "PAPI_create_eventset – Create a new empty PAPI EventSet."
---

<p>PAPI_create_eventset – Create a new empty PAPI EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
PAPI_create_eventset( int * EventSet );</p>
<p><b>PAPI_create_eventset</b> creates a new EventSet pointed to by EventSet, which must be initialized to PAPI_NULL before calling this routine. The user may then add hardware events to the event set by calling <b>PAPI_add_event</b> or similar routines.</p>
<p><b>Note</b></p>
<p>PAPI-C uses a late binding model to bind EventSets to components. When an EventSet is first created it is not bound to a component. This will cause some API calls that modify EventSet options to fail. An EventSet can be bound to a component explicitly by calling <b>PAPI_assign_eventset_component</b> or implicitly by calling <b>PAPI_add_event</b> or similar routines.</p>
<p><b>Parameters</b></p>
<p><i>*EventSet</i> Address of an integer location to store the new EventSet handle.</p>
<p><b>Exceptions</b></p>
<p><i>PAPI_EINVAL</i> The argument handle has not been initialized to PAPI_NULL or the argument is a NULL pointer.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p><b>Examples:</b></p> 

<pre>int EventSet = PAPI_NULL;
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
// Add Total Instructions Executed to our EventSet
if ( PAPI_add_event( EventSet, PAPI_TOT_INS)  != PAPI_OK )
handle_error( 1 ); 
</pre> <p><b>See also</b></p>
<p><b>PAPI_add_event</b>
<br/>
<b>PAPI_assign_eventset_component</b>
<br/>
<b>PAPI_destroy_eventset</b>
<br/>
<b>PAPI_cleanup_eventset</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
