---
title: "papi_detach(3)"
name: "papi_detach"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_detach/"
description: "PAPI_detach – Detach PAPI event set from previously specified thread id and restore to executing thread."
---

<p>PAPI_detach – Detach PAPI event set from previously specified thread id and restore to executing thread.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int <b>PAPI_detach( int EventSet, unsigned long tid )</b>;</p>
<p><b>PAPI_detach</b> is a wrapper function that calls <b>PAPI_set_opt</b> to allow PAPI to monitor performance counts on a thread other than the one currently executing. This is sometimes referred to as third party monitoring. <b>PAPI_attach</b> connects the specified EventSet to the specified thread; <b>PAPI_detach</b> breaks that connection and restores the EventSet to the original executing thread.</p>
<p><b>Parameters</b></p>
<p><i>EventSet</i> An integer handle for a PAPI EventSet as created by <b>PAPI_create_eventset</b>.
<br/>
<i>tid</i> A thread id as obtained from, for example, <b>PAPI_list_threads</b> or <b>PAPI_thread_id</b>.</p>
<p><b>Return values</b></p>
<p><i>PAPI_ECMP</i> This feature is unsupported on this component.
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOEVST</i> The event set specified does not exist.
<br/>
<i>PAPI_EISRUN</i> The event set is currently counting events.</p>
<p><b>Examples:</b></p> 

<pre>int EventSet = PAPI_NULL;
unsigned long pid;
pid = fork( );
if ( pid &lt;= 0 )
exit( 1 );
if ( PAPI_create_eventset( &amp;EventSet ) != PAPI_OK )
exit( 1 );
// Add Total Instructions Executed to our EventSet
if ( PAPI_add_event( EventSet, PAPI_TOT_INS ) != PAPI_OK )
exit( 1 );
// Attach this EventSet to the forked process
if ( PAPI_attach( EventSet, pid ) != PAPI_OK )
exit( 1 );
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_opt</b>
<br/>
<b>PAPI_list_threads</b>
<br/>
<b>PAPI_thread_id</b>
<br/>
<b>PAPI_thread_init</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
