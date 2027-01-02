---
title: "unw_is_signal_frame(3)"
name: "unw_is_signal_frame"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_is_signal_frame/"
description: "unw_is_signal_frame – check if current frame is a signal frame"
---

<p>unw_is_signal_frame -- check if current frame is a signal frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_is_signal_frame(unw_cursor_t *cp);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_is_signal_frame() routine returns a positive value if the current frame identified by cp is a signal frame, also known as a signal trampoline, and a value of 0 otherwise. For the purpose of this discussion, a signal frame is a frame that was created in response to a potentially asynchronous interruption. For UNIX and UNIX-like platforms, such frames are normally created by the kernel when delivering a signal. In a kernel environment, a signal frame might, for example, correspond to a frame created in response to a device interrupt.</p>
<p>Signal frames are somewhat unusual because the asynchronous nature of the events that create them require storing the contents of registers that are normally treated as scratch (``caller-saved'') registers.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_is_signal_frame() returns a positive value if the current frame is a signal frame, or 0 if it is not. Otherwise, a negative value of one of the error codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_is_signal_frame() is thread safe as well as safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_ENOINFO</dt> 
<dd>Libunwind is unable to determine whether or not the current frame is a signal frame.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_get_reg(3libunwind), unw_set_reg(3libunwind), unw_get_fpreg(3libunwind), unw_set_fpreg(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
