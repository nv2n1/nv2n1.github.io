---
title: "_U_dyn_register(3)"
name: "_u_dyn_register"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_u_dyn_register/"
description: "_U_dyn_register – register unwind info for dynamically generated code"
---

<p>_U_dyn_register -- register unwind info for dynamically generated code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
void _U_dyn_register(unw_dyn_info_t *di);</code></pre><h2>DESCRIPTION</h2>
<p>The _U_dyn_register() routine registers unwind info for a dynamically generated procedure. The procedure's unwind info is described by a structure of type unw_dyn_info_t (see libunwind-dynamic(3libunwind)). A pointer to this structure is passed in argument di.</p>
<p>The _U_dyn_register() routine is guaranteed to execute in constant time (in the absence of contention from concurrent calls to _U_dyn_register() or _U_dyn_cancel()).</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>_U_dyn_register() is thread safe but <i>not</i> safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind-dynamic(3libunwind), _U_dyn_cancel(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
