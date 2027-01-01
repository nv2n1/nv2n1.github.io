---
title: "rte_flow_error(3)"
name: "rte_flow_error"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_error/"
description: "rte_flow_error"
---

<p>rte_flow_error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_error_type type const void * cause const char * message</p><h2>Detailed Description</h2>
<p>Verbose error structure definition.</p>

<p>This object is normally allocated by applications and set by PMDs, the message points to a constant string which does not need to be freed by the application, however its pointer can be considered valid only as long as its associated DPDK port remains configured. Closing the underlying device or unloading the PMD invalidates it.</p>

<p>Both cause and message may be NULL regardless of the error type.</p>
<p>Definition at line <b>4378</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_error_type</b> type</h3>
<p>Cause field and error types.</p>
<p>Definition at line <b>4379</b> of file <b>rte_flow.h</b>.</p> <h3>const void* cause</h3>
<p>Object responsible for the error.</p>
<p>Definition at line <b>4380</b> of file <b>rte_flow.h</b>.</p> <h3>const char* message</h3>
<p>Human-readable error message.</p>
<p>Definition at line <b>4381</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
