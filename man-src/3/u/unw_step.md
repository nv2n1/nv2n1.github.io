---
title: "unw_step(3)"
name: "unw_step"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_step/"
description: "unw_step – advance to next stack frame"
---

<p>unw_step -- advance to next stack frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_step(unw_cursor_t *cp);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_step() routine advances the unwind cursor cp to the next older, less deeply nested stack frame.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_step() returns a positive value if the updated cursor refers to a valid stack frame, or 0 if the previous stack frame was the last frame in the chain. On error, the negative value of one of the error-codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_step() is thread-safe. If cursor cp is in the local address-space, this routine is also safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_EUNSPEC</dt> 
<dd>An unspecified error occurred.</dd> 
<dt>UNW_ENOINFO</dt> 
<dd>Libunwind was unable to locate the unwind-info needed to complete the operation.</dd> 
<dt>UNW_EBADVERSION</dt> 
<dd>The unwind-info needed to complete the operation has a version or a format that is not understood by libunwind.</dd> 
<dt>UNW_EINVALIDIP</dt> 
<dd>The instruction-pointer (``program-counter'') of the next stack frame is invalid (e.g., not properly aligned).</dd> 
<dt>UNW_EBADFRAME</dt> 
<dd>The next stack frame is invalid.</dd> 
<dt>UNW_ESTOPUNWIND</dt> 
<dd>Returned if a call to find_proc_info() returned -UNW_ESTOPUNWIND.</dd>
</dl>
<p>In addition, unw_step() may return any error returned by the find_proc_info(), get_dyn_info_list_addr(), access_mem(), access_reg(), or access_fpreg() call-backs (see unw_create_addr_space(3libunwind)).</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_create_addr_space(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
