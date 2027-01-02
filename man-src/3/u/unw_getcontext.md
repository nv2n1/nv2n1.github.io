---
title: "unw_getcontext(3)"
name: "unw_getcontext"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_getcontext/"
description: "unw_getcontext – get initial machine-state"
---

<p>unw_getcontext -- get initial machine-state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_getcontext(unw_context_t *ucp);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_getcontext() routine initializes the context structure pointed to by ucp with the machine state of the call site. The exact set of registers stored by unw_getcontext() is platform-specific, but, in general, at least all preserved (``callee-saved'') and all frame-related registers, such as the stack pointer, will be stored.</p>
<p>This routine is normally implemented as a macro and applications should not attempt to take its address.</p> <h2>PLATFORM-SPECIFIC NOTES</h2>
<p>On IA-64, unw_context_t has a layout that is compatible with that of ucontext_t and such structures can be initialized with getcontext() instead of unw_getcontext(). However, the reverse is <i>not</i> true and it is <i>not</i> safe to use structures initialized by unw_getcontext() in places where a structure initialized by getcontext() is expected. The reason for this asymmetry is that unw_getcontext() is optimized for maximum performance and does not, for example, save the signal mask.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_getcontext() returns 0. Otherwise, a value of -1 is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_getcontext() is thread safe as well as safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_init_local(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
