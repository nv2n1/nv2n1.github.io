---
title: "explain_write(3)"
name: "explain_write"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_write/"
description: "explain_write – explain write(2) errors"
---

<p>explain_write – explain <a href="/docs/linux/man/2-write/">write</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/write.h&gt;
const char *explain_write(int fildes, const void *data, long data_size);
const char *explain_errno_write(int errnum, int fildes, const void *data, long data_size);
void explain_message_write(char *message, int message_size, int fildes, const void *data, long data_size);
void explain_message_errno_write(char *message, int message_size, int errnum, int fildes, const void *data, long data_size);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for <i><a href="/docs/linux/man/2-write/">write</a></i>(2) errors .</p> <h3>explain_write</h3>
<p>const char *explain_write(int fildes, const void *data, long data_size);</p>
<p>The explain_write function may be used to obtain a human readable explanation of what went wrong in a <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The error number will be picked up from the <i>errno</i> global variable.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>sszie_t n = write(fd, data, data_size);
if (n &lt; 0)
{
    fprintf(stderr, '%s0, explain_read(fd, data, data_size));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_write</h3>
<p>const char *explain_errno_write(int errnum, int fildes, const void *data, long data_size);</p>
<p>The explain_errno_write function may be used to obtain a human readable explanation of what went wrong in a <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>sszie_t n = write(fd, data, data_size);
if (n &lt; 0)
{
    int err = errno;
    fprintf(stderr, '%s0, explain_errno_read(errnum, fd, data,
        data_size));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtain from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_write</h3>
<p>void explain_message_write(char *message, int message_size, int fildes, const void *data, long data_size);</p>
<p>The explain_message_write function may be used to obtain a human readable explanation of what went wrong in a <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The error number will be picked up from the <i>errno</i> global variable.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>sszie_t n = write(fd, data, data_size);
if (n &lt; 0)
{
    char message[3000];
    explain_message_read(message, sizeof(message), fd, data,
        data_size));
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd>
</dl>
<p><b>Note:</b> Given a suitably thread safe buffer, this function is thread safe.</p> <h3>explain_message_errno_write</h3>
<p>void explain_message_errno_write(char * message, int message_size, int errnum, int fildes, const void *data, long data_size);</p>
<p>The explain_message_errno_write function may be used to obtain a human readable explanation of what went wrong in a <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>sszie_t n = write(fd, data, data_size);
if (n &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_read(message, sizeof(message), errno,
        fd, data, data_size));
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtain from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd>
</dl>
<p><b>Note:</b> Given a suitably thread safe buffer, this function is thread safe.</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
