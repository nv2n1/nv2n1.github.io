---
title: "unw_get_fpreg(3)"
name: "unw_get_fpreg"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_get_fpreg/"
description: "unw_get_fpreg – get contents of floating-point register"
---

<p>unw_get_fpreg -- get contents of floating-point register</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_get_fpreg(unw_cursor_t *cp, unw_regnum_t reg, unw_fpreg_t *valp);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_get_fpreg() routine reads the value of floating-point register reg in the stack frame identified by cursor cp and stores the value in the variable pointed to by valp.</p>
<p>The register numbering is target-dependent and described in separate manual pages (e.g., libunwind-ia64(3libunwind) for the IA-64 target). Furthermore, the exact set of accessible registers may depend on the type of frame that cp is referring to. For ordinary stack frames, it is normally possible to access only the preserved (``callee-saved'') registers and frame-related registers (such as the stack-pointer). However, for signal frames (see unw_is_signal_frame(3libunwind)), it is usually possible to access all registers.</p>
<p>Note that unw_get_fpreg() can only read the contents of floating-point registers. See unw_get_fpreg(3libunwind) for a way to read registers which fit in a single word.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_get_fpreg() returns 0. Otherwise the negative value of one of the error codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_get_fpreg() is thread safe as well as safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_EUNSPEC</dt> 
<dd>An unspecified error occurred.</dd> 
<dt>UNW_EBADREG</dt> 
<dd>An attempt was made to read a register that is either invalid or not accessible in the current frame.</dd>
</dl>
<p>In addition, unw_get_fpreg() may return any error returned by the access_mem(), access_reg(), and access_fpreg() call-backs (see unw_create_addr_space(3libunwind)).</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), libunwind-ia64(3libunwind), unw_get_reg(3libunwind), unw_is_fpreg(3libunwind), unw_is_signal_frame(3libunwind), unw_set_fpreg(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
