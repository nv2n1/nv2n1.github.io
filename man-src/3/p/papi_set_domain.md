---
title: "papi_set_domain(3)"
name: "papi_set_domain"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_set_domain/"
description: "PAPI_set_domain – Set the default counting domain for new event sets bound to the cpu component."
---

<p>PAPI_set_domain – Set the default counting domain for new event sets bound to the cpu component.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_set_domain( int domain );</p>
<p><b>Parameters</b></p>
<p><i>domain</i> one of the following constants as defined in the <b>papi.h</b> header file</p><ul> <li>PAPI_DOM_USER User context counted</li> <li>PAPI_DOM_KERNEL Kernel/OS context counted</li> <li>PAPI_DOM_OTHER Exception/transient mode counted</li> <li>PAPI_DOM_SUPERVISOR Supervisor/hypervisor context counted</li> <li>PAPI_DOM_ALL All above contexts counted</li> <li>PAPI_DOM_MIN The smallest available context</li> <li>PAPI_DOM_MAX The largest available context  </li>
</ul> <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> One or more of the arguments is invalid.</p> <p><b>PAPI_set_domain</b> sets the default counting domain for all new event sets created by <b>PAPI_create_eventset</b> in all threads. This call implicitly sets the domain for the cpu component (component 0) and is included to preserve backward compatibility.</p>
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
ret = PAPI_set_domain(PAPI_DOM_KERNEL);
if (ret != PAPI_OK) handle_error(ret);
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_set_cmp_domain</b> <b>PAPI_set_granularity</b> <b>PAPI_set_opt</b> <b>PAPI_get_opt</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
