---
title: "rdma_event_str(3)"
name: "rdma_event_str"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_event_str/"
description: "rdma_event_str – Returns a string representation of an rdma cm event."
---

<p>rdma_event_str – Returns a string representation of an rdma cm event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;</code></pre><p>char * rdma_event_str (enumrdma_cm_event_type event );"</p><h2>ARGUMENTS</h2>
<dl> 
<dt>event</dt> 
<dd>Asynchronous event.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns a string representation of an asynchronous event.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a static character string corresponding to the event.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3)</p>
