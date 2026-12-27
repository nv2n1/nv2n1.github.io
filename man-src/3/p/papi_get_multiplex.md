---
title: "papi_get_multiplex(3)"
name: "papi_get_multiplex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_multiplex/"
description: "PAPI_get_multiplex – Get the multiplexing status of specified event set."
---

<p>PAPI_get_multiplex – Get the multiplexing status of specified event set.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_get_multiplex( int EventSet );</p>
<p><b>Fortran Interface:</b></p>
<p>#include fpapi.h
<br/> <b>PAPIF_get_multiplex( C_INT EventSet, C_INT check )</b></p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> an integer handle for a PAPI event set as created by <b>PAPI_create_eventset</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid, or the EventSet is already multiplexed.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The EventSet is currently counting events.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p><b>PAPI_get_multiplex</b> tests the state of the PAPI_MULTIPLEXING flag in the specified event set, returning <i>TRUE</i> if a PAPI event set is multiplexed, or FALSE if not.</p>

<p><b>Example:</b></p> 

<pre>int EventSet = PAPI_NULL;
int ret;
 
// Create an empty EventSet
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
// Bind it to the CPU component
ret = PAPI_assign_eventset_component(EventSet, 0);
if (ret != PAPI_OK) handle_error(ret);
// Check  current multiplex status
ret = PAPI_get_multiplex(EventSet);
if (ret == TRUE) printf(&quot;This event set is ready for multiplexing\n.&quot;)
if (ret == FALSE) printf(&quot;This event set is not enabled for multiplexing\n.&quot;)
if (ret &lt; 0) handle_error(ret);
// Turn on multiplexing
ret = PAPI_set_multiplex(EventSet);
if ((ret == PAPI_EINVAL) &amp;&amp; (PAPI_get_multiplex(EventSet) == TRUE))
  printf(&quot;This event set already has multiplexing enabled\n&quot;);
else if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_multiplex_init</b></p><p><b>PAPI_set_opt</b></p>
<p><b>PAPI_create_eventset</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
