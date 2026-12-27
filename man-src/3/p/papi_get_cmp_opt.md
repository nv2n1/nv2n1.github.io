---
title: "papi_get_cmp_opt(3)"
name: "papi_get_cmp_opt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_cmp_opt/"
description: "PAPI_get_cmp_opt – Get component specific PAPI options."
---

<p>PAPI_get_cmp_opt – Get component specific PAPI options.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>option</i> is an input parameter describing the course of action. Possible values are defined in <b>papi.h</b> and briefly described in the table below. The Fortran calls are implementations of specific options.
<br/>
<i>ptr</i> is a pointer to a structure that acts as both an input and output parameter.
<br/>
<i>cidx</i> An integer identifier for a component. By convention, component 0 is always the cpu component.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.</p>
<p>PAPI_get_opt() and PAPI_set_opt() query or change the options of the PAPI library or a specific event set created by <b>PAPI_create_eventset</b> . Some options may require that the eventset be bound to a component before they can execute successfully. This can be done either by adding an event or by explicitly calling <b>PAPI_assign_eventset_component</b> .</p>
<p>The C interface for these functions passes a pointer to the <b>PAPI_option_t</b> structure. Not all options require or return information in this structure, and not all options are implemented for both get and set. Some options require a component index to be provided. These options are handled explicitly by the PAPI_get_cmp_opt() call for 'get' and implicitly through the option structure for 'set'. The Fortran interface is a series of calls implementing various subsets of the C interface. Not all options in C are available in Fortran.</p>
<p><b>Note</b></p>
<p>Some options, such as PAPI_DOMAIN and PAPI_MULTIPLEX, are also available as separate entry points in both C and Fortran.</p>
<p>The reader is urged to see the example code in the PAPI distribution for usage of <b>PAPI_get_opt</b>. The file <b>papi.h</b> contains definitions for the structures unioned in the <b>PAPI_option_t</b> structure.</p>
<p><b>See also</b></p>
<p><b>PAPI_set_debug</b> <b>PAPI_set_multiplex</b> <b>PAPI_set_domain</b> <b>PAPI_option_t</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
