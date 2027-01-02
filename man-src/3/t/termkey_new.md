---
title: "termkey_new(3)"
name: "termkey_new"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_new/"
description: "termkey_new, termkey_destroy – create or destroy new termkey instance"
---

<p>termkey_new, termkey_destroy – create or destroy new termkey instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TERMKEY_CHECK_VERSION;
TermKey *termkey_new(int fd, int flags);
TermKey *termkey_new_abstract(const char *term, int flags);
void termkey_destroy(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_new</b>() creates a new <b>termkey</b>(7) instance connected to the file handle opened by <i>fd</i> using the <i>flags</i>. The <i>TermKey</i> structure should be considered opaque; its contents are not intended for use outside of the library.</p>
<p><b>termkey_new_abstract</b>() creates a new <b>termkey</b>() instance with no file handle associated. As this is usually done for handling other sources of terminal byte input, it also takes a string indicating the termtype to use.</p>
<p><b>termkey_destroy</b>() destroys the given instance and releases any resources controlled by it. It will not close the underlying filehandle given as the <i>fd</i> argument to <b>termkey_new</b>().</p>
<p>The constructor attempts to detect if the current locale is <small>UTF-8</small> aware or not, and sets either the <b>TERMKEY_FLAG_UTF8</b> or <b>TERMKEY_FLAG_RAW</b> flag. One of these two bits will always be in effect. The current flags in effect can be obtained by <b>termkey_get_flags</b>(3).</p>
<p>If a file handle is provided, the terminfo driver may send a string to initialise or set the state of the terminal before <b>termkey_new</b>() returns. This will not be done if no file handle is provided, or if the file handle is a pipe (<b>S_ISFIFO</b>()). In this case it will be the caller's responsibility to ensure the terminal is in the correct mode. Once initialised, the terminal can be stopped by <b>termkey_stop</b>(3), and started again by <b>termkey_start</b>(3).</p>
<p>This behaviour is modified by the <b>TERMKEY_FLAG_NOSTART</b> flag. If passed in the <i>flags</i> argument then the instance will not be started yet by the constructor; the caller must invoke <b>termkey_start</b>() at some future point before the instance will be usable.</p> <h2>VERSION CHECK MACRO</h2>
<p>Before calling any functions in the <b>termkey</b> library, an application should use the <b>TERMKEY_CHECK_VERSION</b> macro to check that the loaded version of the library is compatible with the version it was compiled against. This should be done early on, ideally just after entering its <b>main</b>() function.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>termkey_new</b>() returns a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure. <b>termkey_destroy</b>() returns no value.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No driver was able to recognise the given terminal type.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>A call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) failed to allocate memory.</dd>
</dl>
<p>Additionally, <b>termkey_new</b>() may fail if <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) or <b><a href="/docs/linux/man/2-write/">write</a></b>(2) fails on the given file handle.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_advisereadable</b>(3), <b>termkey_getkey</b>(3), <b>termkey_get_flags</b>(3), <b>termkey_get_fd</b>(3), <b>termkey_get_buffer_remaining</b>(3), <b>termkey_get_buffer_size</b>(3), <b>termkey</b>(7)</p>
