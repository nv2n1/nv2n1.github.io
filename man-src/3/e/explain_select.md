---
title: "explain_select(3)"
name: "explain_select"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_select/"
description: "explain_select – explain select(2) errors"
---

<p>explain_select – explain <a href="/docs/linux/man/2-select/">select</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/select.h&gt; #include &lt;libexplain/select.h&gt;
const char *explain_select(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);
const char *explain_errno_select(int errnum, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);
void explain_message_select(char *message, int message_size, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);
void explain_message_errno_select(char *message, int message_size, int errnum, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</p> <h3>explain_select</h3>
<p>const char *explain_select(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</p>
<p>The <b>explain_select</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (select(nfds, readfds, writefds, exceptfds, timeout) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_select(nfds,
        readfds, writefds, exceptfds, timeout));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>nfds</i></dt> 
<dd>The original nfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>readfds</i></dt> 
<dd>The original readfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>writefds</i></dt> 
<dd>The original writefds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>exceptfds</i></dt> 
<dd>The original exceptfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>timeout</i></dt> 
<dd>The original timeout, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_select</h3>
<p>const char *explain_errno_select(int errnum, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</p>
<p>The <b>explain_errno_select</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (select(nfds, readfds, writefds, exceptfds, timeout) &lt; 0)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_select(err,
        nfds, readfds, writefds, exceptfds, timeout));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>nfds</i></dt> 
<dd>The original nfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>readfds</i></dt> 
<dd>The original readfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>writefds</i></dt> 
<dd>The original writefds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>exceptfds</i></dt> 
<dd>The original exceptfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>timeout</i></dt> 
<dd>The original timeout, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_select</h3>
<p>void explain_message_select(char *message, int message_size, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</p>
<p>The <b>explain_message_select</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (select(nfds, readfds, writefds, exceptfds, timeout) &lt; 0)
{
    char message[3000];
    explain_message_select(message, sizeof(message),
        nfds, readfds, writefds, exceptfds, timeout);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>nfds</i></dt> 
<dd>The original nfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>readfds</i></dt> 
<dd>The original readfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>writefds</i></dt> 
<dd>The original writefds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>exceptfds</i></dt> 
<dd>The original exceptfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>timeout</i></dt> 
<dd>The original timeout, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd>
</dl> <h3>explain_message_errno_select</h3>
<p>void explain_message_errno_select(char *message, int message_size, int errnum, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</p>
<p>The <b>explain_message_errno_select</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (select(nfds, readfds, writefds, exceptfds, timeout) &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_select(message, sizeof(message), err,
        nfds, readfds, writefds, exceptfds, timeout);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>nfds</i></dt> 
<dd>The original nfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>readfds</i></dt> 
<dd>The original readfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>writefds</i></dt> 
<dd>The original writefds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>exceptfds</i></dt> 
<dd>The original exceptfds, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>timeout</i></dt> 
<dd>The original timeout, exactly as passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-select/">select</a></i>(2)</dt> 
<dd>blah blah</dd> 
<dt><i>explain_select_or_die</i>(3)</dt> 
<dd>blah blah and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
