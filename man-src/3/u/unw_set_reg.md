---
title: "unw_set_reg(3)"
name: "unw_set_reg"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_set_reg/"
description: "unw_set_reg – set register contents"
---

<p>unw_set_reg -- set register contents</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_set_reg(unw_cursor_t *cp, unw_regnum_t reg, unw_word_t val);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_set_reg() routine sets the value of register reg in the stack frame identified by cursor cp to the value passed in val.</p>
<p>The register numbering is target dependent and described in separate manual pages (e.g., libunwind-ia64(3libunwind) for the IA-64 target). Furthermore, the exact set of accessible registers may depend on the type of frame that cp is referring to. For ordinary stack frames, it is normally possible to access only the preserved (``callee-saved'') registers and frame-related registers (such as the stack pointer). However, for signal frames (see unw_is_signal_frame(3libunwind)), it is usually possible to access all registers.</p>
<p>Note that unw_set_reg() can only write the contents of registers whose values fit in a single word. See unw_set_fpreg(3libunwind) for a way to write registers which do not fit this constraint.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_set_reg() returns 0. Otherwise the negative value of one of the error codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_set_reg() is thread-safe as well as safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_EUNSPEC</dt> 
<dd>An unspecified error occurred.</dd> 
<dt>UNW_EBADREG</dt> 
<dd>An attempt was made to write a register that is either invalid or not accessible in the current frame.</dd> 
<dt>UNW_EREADONLY</dt> 
<dd>An attempt was made to write to a read-only register.</dd>
</dl>
<p>In addition, unw_set_reg() may return any error returned by the access_mem(), access_reg(), and access_fpreg() callbacks (see unw_create_addr_space(3libunwind)).</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), libunwind-ia64(3libunwind), unw_get_reg(3libunwind), unw_is_signal_frame(3libunwind), unw_set_fpreg(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
