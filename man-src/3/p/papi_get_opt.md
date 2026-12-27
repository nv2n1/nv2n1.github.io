---
title: "papi_get_opt(3)"
name: "papi_get_opt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_opt/"
description: "PAPI_get_opt – Get PAPI library or event set options."
---

<p>PAPI_get_opt – Get PAPI library or event set options.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_get_opt( int option, PAPI_option_t * ptr );</p>
<p><b>Parameters</b></p>
<p><i>option</i> Defines the option to get. Possible values are briefly described in the table below.
<br/>
<i>ptr</i> Pointer to a structure determined by the selected option. See <b>PAPI_option_t</b> for a description of possible structures.</p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> The specified option or parameter is invalid.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.
<br/>
<i>PAPI_ECMP</i> The option is not implemented for the current component.
<br/>
<i>PAPI_ENOINIT</i> specified option requires PAPI to be initialized first.</p>
<p>PAPI_get_opt() queries the options of the PAPI library or a specific event set created by <b>PAPI_create_eventset</b>. Some options may require that the eventset be bound to a component before they can execute successfully. This can be done either by adding an event or by explicitly calling <b>PAPI_assign_eventset_component</b>.</p>
<p>Ptr is a pointer to the <b>PAPI_option_t</b> structure, which is actually a union of different structures for different options. Not all options require or return information in these structures. Each returns different values in the structure. Some options require a component index to be provided. These options are handled explicitly by the PAPI_get_cmp_opt() call.</p>
<p><b>Note</b></p>
<p>Some options, such as PAPI_DOMAIN and PAPI_MULTIPLEX are also available as separate entry points in both C and Fortran.</p>
<p>The reader is encouraged to peruse the ctests code in the PAPI distribution for examples of usage of <b>PAPI_set_opt</b>.</p>
<p><b>Possible values for the PAPI_get_opt option parameter</b></p> <p>OPTION DEFINITION PAPI_DEFDOM Get default counting domain for newly created event sets. Requires a component index. PAPI_DEFGRN Get default counting granularity. Requires a component index. PAPI_DEBUG Get the PAPI debug state and the debug handler. The debug state is specified in ptr-&gt;debug.level. The debug handler is specified in ptr-&gt;debug.handler. <br/> For further information regarding debug states and the behavior of the handler, see PAPI_set_debug. PAPI_MULTIPLEX Get current multiplexing state for specified EventSet. PAPI_DEF_ITIMER Get the type of itimer used in software multiplexing, overflowing and profiling. PAPI_DEF_MPX_NS Get the sampling time slice in nanoseconds for multiplexing and overflow. PAPI_DEF_ITIMER_NS See PAPI_DEF_MPX_NS. PAPI_ATTACH Get thread or process id to which event set is attached. Returns TRUE if currently attached. PAPI_CPU_ATTACH Get ptr-&gt;cpu.cpu_num and Attach state for EventSet specified in ptr-&gt;cpu.eventset. PAPI_DETACH Get thread or process id to which event set is attached. Returns TRUE if currently attached. PAPI_DOMAIN Get domain for EventSet specified in ptr-&gt;domain.eventset. Will error if eventset is not bound to a component. PAPI_GRANUL Get granularity for EventSet specified in ptr-&gt;granularity.eventset. Will error if eventset is not bound to a component. PAPI_INHERIT Get current inheritance state for specified EventSet. PAPI_PRELOAD Get LD_PRELOAD environment equivalent. PAPI_CLOCKRATE Get clockrate in MHz. PAPI_MAX_CPUS Get number of CPUs. PAPI_EXEINFO Get Executable addresses for text/data/bss. PAPI_HWINFO Get information about the hardware. PAPI_LIB_VERSION Get the full PAPI version of the library. This does not require PAPI to be initialized first. PAPI_MAX_HWCTRS Get number of counters. Requires a component index. PAPI_MAX_MPX_CTRS Get maximum number of multiplexing counters. Requires a component index. PAPI_SHLIBINFO Get shared library information used by the program. PAPI_COMPONENTINFO Get the PAPI features the specified component supports. Requires a component index.</p>
 <p><b>See also</b></p>
<p><b>PAPI_get_multiplex</b></p><p><b>PAPI_get_cmp_opt</b></p>
<p><b>PAPI_set_opt</b></p>
<p><b>PAPI_option_t</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
