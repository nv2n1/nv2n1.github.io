---
title: "papi_set_cmp_granularity(3)"
name: "papi_set_cmp_granularity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_set_cmp_granularity/"
description: "PAPI_set_cmp_granularity – Set the default counting granularity for eventsets bound to the specified component."
---

<p>PAPI_set_cmp_granularity – Set the default counting granularity for eventsets bound to the specified component.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_set_cmp_granularity( int granularity, int cidx );</p>
<p><b>Parameters</b></p>
<p><i>granularity</i> one of the following constants as defined in the <b>papi.h</b> header file</p><ul> <li>PAPI_GRN_THR Count each individual thread</li> <li>PAPI_GRN_PROC Count each individual process</li> <li>PAPI_GRN_PROCG Count each individual process group</li> <li>PAPI_GRN_SYS Count the current CPU</li> <li>PAPI_GRN_SYS_CPU Count all CPUs individually</li> <li>PAPI_GRN_MIN The finest available granularity</li> <li>PAPI_GRN_MAX The coarsest available granularity</li>
</ul>
<p><i>cidx</i> An integer identifier for a component. By convention, component 0 is always the cpu component.</p>
 <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOCMP</i> The argument cidx is not a valid component.</p> <p><b>PAPI_set_cmp_granularity</b> sets the default counting granularity for all new event sets, and requires an explicit component argument. Event sets that are already in existence are not affected.</p>
<p>To change the granularity of an existing event set, please see <b>PAPI_set_opt</b>. The reader should note that the granularity of an event set affects only the mode in which the counter continues to run.</p>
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
ret = PAPI_set_cmp_granularity(PAPI_GRN_PROC, 0);
if (ret != PAPI_OK) handle_error(ret);
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_granularity</b> <b>PAPI_set_domain</b> <b>PAPI_set_opt</b> <b>PAPI_get_opt</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
