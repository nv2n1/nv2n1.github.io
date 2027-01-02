---
title: "unw_is_fpreg(3)"
name: "unw_is_fpreg"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_is_fpreg/"
description: "unw_is_fpreg – check if a register is a floating-point register"
---

<p>unw_is_fpreg -- check if a register is a floating-point register</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_is_fpreg(unw_regnum_t reg);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_is_fpreg() routine checks whether register number reg is a floating-point register.</p>
<p>This routine is normally implemented as a macro and applications should not attempt to take its address.</p> <h2>RETURN VALUE</h2>
<p>The unw_is_fpreg() routine returns a non-zero value if reg is a floating-point register. Otherwise, it returns a value of 0.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_is_fpreg() is thread safe as well as safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_get_reg(3libunwind), unw_set_reg(3libunwind), unw_get_fpreg(3libunwind), unw_set_fpreg(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
