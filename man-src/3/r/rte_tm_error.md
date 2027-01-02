---
title: "rte_tm_error(3)"
name: "rte_tm_error"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_error/"
description: "rte_tm_error"
---

<p>rte_tm_error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_tm_error_type type const void * cause const char * message</p><h2>Detailed Description</h2>
<p>Verbose error structure definition.</p>

<p>This object is normally allocated by applications and set by PMDs, the message points to a constant string which does not need to be freed by the application, however its pointer can be considered valid only as long as its associated DPDK port remains configured. Closing the underlying device or unloading the PMD invalidates it.</p>

<p>Both cause and message may be NULL regardless of the error type.</p>
<p>Definition at line <b>1218</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_tm_error_type</b> type</h3>
<p>Cause field and error type.</p>
<p>Definition at line <b>1219</b> of file <b>rte_tm.h</b>.</p> <h3>const void* cause</h3>
<p>Object responsible for the error.</p>
<p>Definition at line <b>1220</b> of file <b>rte_tm.h</b>.</p> <h3>const char* message</h3>
<p>Human-readable error message.</p>
<p>Definition at line <b>1221</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
