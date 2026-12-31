---
title: "tspi_context_connect(3)"
name: "tspi_context_connect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_connect/"
description: "Tspi_Context_Connect- connect a TSP to a Core Services daemon"
---

<p>Tspi_Context_Connect- connect a TSP to a Core Services daemon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_Connect(TSS_HCONTEXT hLocalContext, UNICODE* wszDestination);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_Connect</b> creates a connetion between the application and the local or remote TSS System.</p> <h2>PARAMETERS</h2> <h3>hLocalContext</h3>
<p>The handle to the context to be connected.</p> <h3>wszDestination</h3>
<p>A null terminated unicode string which specifies the local or remote system to which one will be connected. If <i>wszDestination</i> is NULL, the connection will be to a local TCS.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_Connect</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hLocalContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_Connect</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_create/">Tspi_Context_Create</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_close/">Tspi_Context_Close</a></b>(3).</p>
