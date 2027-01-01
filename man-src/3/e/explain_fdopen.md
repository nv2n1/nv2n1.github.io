---
title: "explain_fdopen(3)"
name: "explain_fdopen"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fdopen/"
description: "explain_fdopen – explain fdopen(3) errors"
---

<p>explain_fdopen – explain <a href="/docs/linux/man/3-fdopen/">fdopen</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fdopen.h&gt;
const char *explain_fdopen(int fildes, const char *flags);
const char *explain_errno_fdopen(int errnum, int fildes, const char *flags);
void explain_message_fdopen(char *message, int message_size, int fildes, const char *flags);
void explain_message_errno_fdopen(char *message, int message_size, int errnum, int fildes, const char *flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</p> <h3>explain_fdopen</h3>
<p>const char *explain_fdopen(int fildes, const char *flags);</p>
<p>The <b>explain_fdopen</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = fdopen(fildes, flags);
if (!fp)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_fdopen(fildes, flags));
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_fdopen_or_die</i>(3) function.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_fdopen</h3>
<p>const char *explain_errno_fdopen(int errnum, int fildes, const char *flags);</p>
<p>The <b>explain_errno_fdopen</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = fdopen(fildes, flags);
if (!fp)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_fdopen(err, fildes, flags));
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_fdopen_or_die</i>(3) function.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_fdopen</h3>
<p>void explain_message_fdopen(char *message, int message_size, int fildes, const char *flags);</p>
<p>The <b>explain_message_fdopen</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = fdopen(fildes, flags);
if (!fp)
{
    char message[3000];
    explain_message_fdopen(message, sizeof(message), fildes, flags);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_fdopen_or_die</i>(3) function.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd>
</dl> <h3>explain_message_errno_fdopen</h3>
<p>void explain_message_errno_fdopen(char *message, int message_size, int errnum, int fildes, const char *flags);</p>
<p>The <b>explain_message_errno_fdopen</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = fdopen(fildes, flags);
if (!fp)
{
    int err = errno;
    char message[3000];
    explain_message_errno_fdopen(message, sizeof(message),
        err, fildes, flags);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_fdopen_or_die</i>(3) function.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3)</dt> 
<dd>stream open functions</dd> 
<dt><i>explain_fdopen_or_die</i>(3)</dt> 
<dd>stream open functions and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
