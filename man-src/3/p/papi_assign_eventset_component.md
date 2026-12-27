---
title: "papi_assign_eventset_component(3)"
name: "papi_assign_eventset_component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_assign_eventset_component/"
description: "PAPI_assign_eventset_component – Assign a component index to an existing but empty EventSet."
---

<p>PAPI_assign_eventset_component – Assign a component index to an existing but empty EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
PAPI_assign_eventset_component( int EventSet, int cidx );</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> An integer identifier for an existing EventSet.
<br/>
<i>cidx</i> An integer identifier for a component. By convention, component 0 is always the cpu component.</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOCMP</i> The argument cidx is not a valid component.
<br/>
<i>PAPI_ENOEVST</i> The EventSet doesn't exist.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p><b>PAPI_assign_eventset_component</b> assigns a specific component index, as specified by cidx, to a new EventSet identified by EventSet, as obtained from <b>PAPI_create_eventset</b>. EventSets are ordinarily automatically bound to components when the first event is added. This routine is useful to explicitly bind an EventSet to a component before setting component related options.</p>
<p><b>Examples:</b></p> 

<pre>int EventSet = PAPI_NULL;
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
// Bind our EventSet to the cpu component
if ( PAPI_assign_eventset_component( EventSet, 0 ) != PAPI_OK )
handle_error( 1 );
// Convert our EventSet to multiplexing
if ( PAPI_set_multiplex( EventSet ) != PAPI_OK )
handle_error( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_opt</b>
<br/>
<b>PAPI_create_eventset</b>
<br/>
<b>PAPI_add_events</b>
<br/>
<b>PAPI_set_multiplex</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
