---
title: "explain_truncate(3)"
name: "explain_truncate"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_truncate/"
description: "explain_truncate – explain truncate(2) errors"
---

<p>explain_truncate – explain <a href="/docs/linux/man/2-truncate/">truncate</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/truncate.h&gt;
const char *explain_truncate(const char *pathname, long long length);
const char *explain_errno_truncate(int errnum, const char *pathname, long long length);
void explain_message_truncate(char *message, int message_size, const char *pathname, long long length);
void explain_message_errno_truncate(char *message, int message_size, int errnum, const char *pathname, long long length);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</p> <h3>explain_truncate</h3>
<p>const char *explain_truncate(const char *pathname, long long length);</p>
<p>The <b>explain_truncate</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (truncate(pathname, length) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_truncate(pathname, length));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt><i>length</i></dt> 
<dd>The original length, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_truncate</h3>
<p>const char *explain_errno_truncate(int errnum, const char *pathname, long long length);</p>
<p>The <b>explain_errno_truncate</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (truncate(pathname, length) &lt; 0)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_truncate(err, pathname, length));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt><i>length</i></dt> 
<dd>The original length, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_truncate</h3>
<p>void explain_message_truncate(char *message, int message_size, const char *pathname, long long length);</p>
<p>The <b>explain_message_truncate</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (truncate(pathname, length) &lt; 0)
{
    char message[3000];
    explain_message_truncate(message, sizeof(message), pathname, length);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt><i>length</i></dt> 
<dd>The original length, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd>
</dl> <h3>explain_message_errno_truncate</h3>
<p>void explain_message_errno_truncate(char *message, int message_size, int errnum, const char *pathname, long long length);</p>
<p>The <b>explain_message_errno_truncate</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (truncate(pathname, length) &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_truncate(message, sizeof(message), err,
        pathname, length);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt><i>length</i></dt> 
<dd>The original length, exactly as passed to the <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2)</dt> 
<dd>truncate a file to a specified length</dd> 
<dt><i>explain_truncate_or_die</i>(3)</dt> 
<dd>truncate a file to a specified length and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
