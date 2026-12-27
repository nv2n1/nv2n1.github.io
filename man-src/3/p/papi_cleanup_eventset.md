---
title: "papi_cleanup_eventset(3)"
name: "papi_cleanup_eventset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_cleanup_eventset/"
description: "PAPI_cleanup_eventset – Empty and destroy an EventSet."
---

<p>PAPI_cleanup_eventset – Empty and destroy an EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_cleanup_eventset( int EventSet );</p>
<p><b>PAPI_cleanup_eventset</b> removes all events from a PAPI event set and turns off profiling and overflow for all events in the EventSet. This can not be called if the EventSet is not stopped.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> An integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid. Attempting to destroy a non-empty event set or passing in a null pointer to be destroyed.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The EventSet is currently counting events.
<br/>
<i>PAPI_EBUG</i> Internal error, send mail to ptools-perfapi@icl.utk.edu and complain.</p>
<p><b>Examples:</b></p> 

<pre>// Remove all events in the eventset
if ( PAPI_cleanup_eventset( EventSet ) != PAPI_OK )
handle_error( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_profil</b>
<br/> <b>PAPI_create_eventset</b>
<br/> <b>PAPI_add_event</b>
<br/> <b>PAPI_stop</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
