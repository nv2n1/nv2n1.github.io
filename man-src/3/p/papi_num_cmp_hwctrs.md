---
title: "papi_num_cmp_hwctrs(3)"
name: "papi_num_cmp_hwctrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_num_cmp_hwctrs/"
description: "PAPI_num_cmp_hwctrs – Return the number of hardware counters for the specified component."
---

<p>PAPI_num_cmp_hwctrs – Return the number of hardware counters for the specified component.</p>
  <h2>Detailed Description</h2>
<p>PAPI_num_cmp_hwctrs() returns the number of counters present in the specified component. By convention, component 0 is always the cpu.</p>
<p>On some components, especially for CPUs, the value returned is a theoretical maximum for estimation purposes only. It might not be possible to easily create an EventSet that contains the full number of events. This can be due to a variety of reasons: 1). Some CPUs (especially Intel and POWER) have the notion of fixed counters that can only measure one thing, usually cycles. 2). Some CPUs have very explicit rules about which event can run in which counter. In this case it might not be possible to add a wanted event even if counters are free. 3). Some CPUs halve the number of counters available when running with SMT (multiple CPU threads) enabled. 4). Some operating systems 'steal' a counter to use for things such as NMI Watchdog timers. The only sure way to see if events will fit is to attempt adding events to an EventSet, and doing something sensible if an error is generated.</p>
<p>PAPI_library_init() must be called in order for this function to return anything greater than 0.</p>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_num_cmp_hwctrs(int cidx );</p>
<p><b>Parameters</b></p>
<p><i>cidx</i> -- An integer identifier for a component. By convention, component 0 is always the cpu component.</p>
<p><b>Example</b></p> 

<pre>// Query the cpu component for the number of counters.
printf(\&quot;%d hardware counters found.\\n\&quot;, PAPI_num_cmp_hwctrs(0));
</pre> <p><b>Returns</b></p>
<p>On success, this function returns a value greater than zero.
<br/> A zero result usually means the library has not been initialized.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
