---
title: "papi_destroy_eventset(3)"
name: "papi_destroy_eventset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_destroy_eventset/"
description: "PAPI_destroy_eventset – Empty and destroy an EventSet."
---

<p>PAPI_destroy_eventset – Empty and destroy an EventSet.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_destroy_eventset( int * EventSet );</p>
<p><b>PAPI_destroy_eventset</b> deallocates the memory associated with an empty PAPI EventSet.</p>
<p><b>Parameters</b></p>
<p><i>*EventSet</i> A pointer to the integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b>. The value pointed to by EventSet is then set to PAPI_NULL on success.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid. Attempting to destroy a non-empty event set or passing in a null pointer to be destroyed.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The EventSet is currently counting events.
<br/>
<i>PAPI_EBUG</i> Internal error, send mail to ptools-perfapi@icl.utk.edu and complain.</p>
<p><b>Examples:</b></p> 

<pre>// Free all memory and data structures, EventSet must be empty.
if ( PAPI_destroy_eventset( &amp;EventSet ) != PAPI_OK )
handle_error( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_profil</b>
<br/> <b>PAPI_create_eventset</b>
<br/> <b>PAPI_add_event</b>
<br/> <b>PAPI_stop</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
