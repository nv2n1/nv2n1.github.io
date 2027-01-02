---
title: "termkey_advisereadable(3)"
name: "termkey_advisereadable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_advisereadable/"
description: "termkey_advisereadable – read more bytes from the underlying terminal"
---

<p>termkey_advisereadable – read more bytes from the underlying terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_advisereadable(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_advisereadable</b>() informs the <b>termkey</b>(7) instance that new input may be available on the underlying file descriptor and so it should call <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to obtain it. If at least one more byte was read it will return <b>TERMKEY_RES_AGAIN</b> to indicate it may be useful to call <b>termkey_getkey</b>(3) again. If no more input was read then <b>TERMKEY_RES_NONE</b> is returned. If there was no buffer space remaining, then <b>TERMKEY_RES_ERROR</b> is returned with <i>errno</i> set to <b>ENOMEM</b>. If no filehandle is associated with this instance, <b>TERMKEY_RES_ERROR</b> is returned with <i>errno</i> set to <b>EBADF</b>.</p>
<p>This function, along with <b>termkey_getkey</b>(3) make it possible to use the termkey instance in an asynchronous program. To provide bytes without using a readable file handle, use <b>termkey_push_bytes</b>(3).</p>
<p>For synchronous usage, <b>termkey_waitkey</b>(3) performs the input blocking task.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_advisereadable</b>() returns one of the following constants:</p>
<dl> 
<dt><b>TERMKEY_RES_AGAIN</b></dt> 
<dd>At least one byte was read.</dd> 
<dt><b>TERMKEY_RES_NONE</b></dt> 
<dd>No nore bytes were read.</dd> 
<dt><b>TERMKEY_RES_ERROR</b></dt> 
<dd>An IO error occurred. <i>errno</i> will be preserved. If the error is <b>EINTR</b> then this will only be returned if <b>TERMKEY_FLAG_EINTR</b> flag is not set; if it is then the IO operation will be retried instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>termkey_getkey</b>(3), <b>termkey_waitkey</b>(3), <b>termkey_set_waittime</b>(3), <b>termkey</b>(7)</p>
