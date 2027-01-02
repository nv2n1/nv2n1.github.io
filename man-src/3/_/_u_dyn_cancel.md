---
title: "_U_dyn_cancel(3)"
name: "_u_dyn_cancel"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_u_dyn_cancel/"
description: "_U_dyn_cancel – cancel unwind-info for dynamically generated code"
---

<p>_U_dyn_cancel -- cancel unwind-info for dynamically generated code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
void _U_dyn_cancel(unw_dyn_info_t *di);</code></pre><h2>DESCRIPTION</h2>
<p>The _U_dyn_cancel() routine cancels the registration of the unwind info for a dynamically generated procedure. Argument di is the pointer to the unw_dyn_info_t structure that describes the procedure's unwind-info.</p>
<p>The _U_dyn_cancel() routine is guaranteed to execute in constant time (in the absence of contention from concurrent calls to _U_dyn_register() or _U_dyn_cancel()).</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>_U_dyn_cancel() is thread safe but <i>not</i> safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind-dynamic(3libunwind), _U_dyn_register(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
