---
title: "papi_set_cmp_domain(3)"
name: "papi_set_cmp_domain"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_set_cmp_domain/"
description: "PAPI_set_cmp_domain – Set the default counting domain for new event sets bound to the specified component."
---

<p>PAPI_set_cmp_domain – Set the default counting domain for new event sets bound to the specified component.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_set_cmp_domain( int domain, int cidx );</p>
<p><b>Parameters</b></p>
<p><i>domain</i> one of the following constants as defined in the <b>papi.h</b> header file</p><ul> <li>PAPI_DOM_USER User context counted</li> <li>PAPI_DOM_KERNEL Kernel/OS context counted</li> <li>PAPI_DOM_OTHER Exception/transient mode counted</li> <li>PAPI_DOM_SUPERVISOR Supervisor/hypervisor context counted</li> <li>PAPI_DOM_ALL All above contexts counted</li> <li>PAPI_DOM_MIN The smallest available context</li> <li>PAPI_DOM_MAX The largest available context</li> <li>PAPI_DOM_HWSPEC Something other than CPU like stuff. Individual components can decode low order bits for more meaning</li>
</ul>
<p><i>cidx</i> An integer identifier for a component. By convention, component 0 is always the cpu component.</p>
 <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOCMP</i> The argument cidx is not a valid component.</p> <p><b>PAPI_set_cmp_domain</b> sets the default counting domain for all new event sets in all threads, and requires an explicit component argument. Event sets that are already in existence are not affected. To change the domain of an existing event set, please see <b>PAPI_set_opt</b>. The reader should note that the domain of an event set affects only the mode in which the counter continues to run. Counts are still aggregated for the current process, and not for any other processes in the system. Thus when requesting PAPI_DOM_KERNEL , the user is asking for events that occur on behalf of the process, inside the kernel.</p>
<p><b>Example:</b></p> 

<pre>int ret;
// Initialize the library
ret = PAPI_library_init(PAPI_VER_CURRENT);
if (ret &gt; 0 &amp;&amp; ret != PAPI_VER_CURRENT) {
  fprintf(stderr,&quot;PAPI library version mismatch!\n&quot;);
  exit(1); 
}
if (ret &lt; 0) handle_error(ret);
// Set the default domain for the cpu component
ret = PAPI_set_cmp_domain(PAPI_DOM_KERNEL,0);
if (ret != PAPI_OK) handle_error(ret);
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_domain</b> <b>PAPI_set_granularity</b> <b>PAPI_set_opt</b> <b>PAPI_get_opt</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
