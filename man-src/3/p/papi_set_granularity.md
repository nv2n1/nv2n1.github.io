---
title: "papi_set_granularity(3)"
name: "papi_set_granularity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_set_granularity/"
description: "PAPI_set_granularity – Set the default counting granularity for eventsets bound to the cpu component."
---

<p>PAPI_set_granularity – Set the default counting granularity for eventsets bound to the cpu component.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_set_granularity( int granularity );</p>
<p><b>Parameters</b></p>
<p><i>--</i> granularity one of the following constants as defined in the <b>papi.h</b> header file</p><ul> <li>PAPI_GRN_THR -- Count each individual thread</li> <li>PAPI_GRN_PROC -- Count each individual process</li> <li>PAPI_GRN_PROCG -- Count each individual process group</li> <li>PAPI_GRN_SYS -- Count the current CPU</li> <li>PAPI_GRN_SYS_CPU -- Count all CPUs individually</li> <li>PAPI_GRN_MIN -- The finest available granularity</li> <li>PAPI_GRN_MAX -- The coarsest available granularity  </li>
</ul> <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.</p> <p><b>PAPI_set_granularity</b> sets the default counting granularity for all new event sets created by <b>PAPI_create_eventset</b>. This call implicitly sets the granularity for the cpu component (component 0) and is included to preserve backward compatibility.</p>
<p><b>Example:</b></p> 

<pre>int ret;
// Initialize the library
ret = PAPI_library_init(PAPI_VER_CURRENT);
if (ret &gt; 0 &amp;&amp; ret != PAPI_VER_CURRENT) {
  fprintf(stderr,&quot;PAPI library version mismatch!\n&quot;);
  exit(1); 
}
if (ret &lt; 0) handle_error(ret);
// Set the default granularity for the cpu component
ret = PAPI_set_granularity(PAPI_GRN_PROC);
if (ret != PAPI_OK) handle_error(ret);
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_cmp_granularity</b> <b>PAPI_set_domain</b> <b>PAPI_set_opt</b> <b>PAPI_get_opt</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
