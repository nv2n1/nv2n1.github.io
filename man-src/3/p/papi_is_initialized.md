---
title: "papi_is_initialized(3)"
name: "papi_is_initialized"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_is_initialized/"
description: "PAPI_is_initialized – check for initialization"
---

<p>PAPI_is_initialized – check for initialization</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>PAPI_NOT_INITED</i> Library has not been initialized
<br/>
<i>PAPI_LOW_LEVEL_INITED</i> Low level has called library init
<br/>
<i>PAPI_HIGH_LEVEL_INITED</i> High level has called library init
<br/>
<i>PAPI_THREAD_LEVEL_INITED</i>
<br/> Threads have been inited</p>
<p><b>Parameters</b></p>
<p><i>version</i> upon initialization, PAPI checks the argument against the internal value of PAPI_VER_CURRENT when the library was compiled. This guards against portability problems when updating the PAPI shared libraries on your system.</p>
<p><b>Examples:</b></p> 

<pre>int retval;
retval = PAPI_library_init(PAPI_VER_CURRENT);
if (retval != PAPI_VER_CURRENT &amp;&amp; retval &gt; 0) {
fprintf(stderr,&quot;PAPI library version mismatch!\en&quot;);
exit(1); }
if (retval &lt; 0)
handle_error(retval);
retval = PAPI_is_initialized();
if (retval != PAPI_LOW_LEVEL_INITED)
handle_error(retval);
</pre>
<p> <br/> PAPI_is_initialized() returns the status of the PAPI library. The PAPI library can be in one of four states, as described under RETURN VALUES.</p> <p><b>See also</b></p>
<p>PAPI</p><p><b>PAPI_thread_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
