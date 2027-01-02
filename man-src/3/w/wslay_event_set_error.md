---
title: "wslay_event_set_error(3)"
name: "wslay_event_set_error"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_set_error/"
description: "wslay_event_set_error – Set error code"
---

<p>wslay_event_set_error – Set error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_set_error(wslay_event_context_ptr ctx, int val)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_set_error()</b> sets error code to tell the library there is an error. This function is typically used in user defined callback functions. See the description of callback function to know which error code should be used.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_set_error()</b> does not return value.</p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
