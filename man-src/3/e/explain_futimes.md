---
title: "explain_futimes(3)"
name: "explain_futimes"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_futimes/"
description: "explain_futimes – explain futimes(3) errors"
---

<p>explain_futimes – explain <a href="/docs/linux/man/3-futimes/">futimes</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/futimes.h&gt;
const char *explain_futimes(int fildes, const struct timeval *tv);
const char *explain_errno_futimes(int errnum, int fildes, const struct timeval *tv);
void explain_message_futimes(char *message, int message_size, int fildes, const struct timeval *tv);
void explain_message_errno_futimes(char *message, int message_size, int errnum, int fildes, const struct timeval *tv);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</p> <h3>explain_futimes</h3>
<p>const char *explain_futimes(int fildes, const struct timeval *tv);</p>
<p>The <b>explain_futimes</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (futimes(fildes, tv) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_futimes(fildes, tv));
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_futimes_or_die</i>(3) function.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt><i>tv</i></dt> 
<dd>The original tv, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_futimes</h3>
<p>const char *explain_errno_futimes(int errnum, int fildes, const struct timeval *tv);</p>
<p>The <b>explain_errno_futimes</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (futimes(fildes, tv) &lt; 0)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_futimes(err, fildes, tv));
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_futimes_or_die</i>(3) function.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt><i>tv</i></dt> 
<dd>The original tv, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_futimes</h3>
<p>void explain_message_futimes(char *message, int message_size, int fildes, const struct timeval *tv);</p>
<p>The <b>explain_message_futimes</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (futimes(fildes, tv) &lt; 0)
{
    char message[3000];
    explain_message_futimes(message, sizeof(message), fildes, tv);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_futimes_or_die</i>(3) function.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt><i>tv</i></dt> 
<dd>The original tv, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd>
</dl> <h3>explain_message_errno_futimes</h3>
<p>void explain_message_errno_futimes(char *message, int message_size, int errnum, int fildes, const struct timeval *tv);</p>
<p>The <b>explain_message_errno_futimes</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (futimes(fildes, tv) &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_futimes(message, sizeof(message), err, fildes, tv);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_futimes_or_die</i>(3) function.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt><i>tv</i></dt> 
<dd>The original tv, exactly as passed to the <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3)</dt> 
<dd>change file timestamps</dd> 
<dt><i>explain_futimes_or_die</i>(3)</dt> 
<dd>change file timestamps and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
