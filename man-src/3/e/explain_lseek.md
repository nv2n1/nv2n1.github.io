---
title: "explain_lseek(3)"
name: "explain_lseek"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_lseek/"
description: "explain_lseek – explain lseek(2) errors"
---

<p>explain_lseek – explain <a href="/docs/linux/man/2-lseek/">lseek</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/lseek.h&gt;
const char *explain_lseek(int fildes, long long offset, int whence);
const char *explain_errno_lseek(int errnum, int fildes, long long offset, int whence);
void explain_message_lseek(char *message, int message_size, int fildes, long long offset, int whence);
void explain_message_errno_lseek(char *message, int message_size, int errnum, int fildes, long long offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) errors.</p> <h3>explain_lseek</h3>
<p>const char *explain_lseek(int fildes, long long offset, int whence);</p>
<p>The explain_lseek function may be used to obtain a human readable explanation of what went wrong in an <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (lseek(fd, offset, whence) == (off_t)-1)
{
    fprintf(stderr, '%s0, explain_lseek(fd, offset, whence);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>offset</i></dt> 
<dd>The original offset, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>whence</i></dt> 
<dd>The original whence, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_lseek</h3>
<p>const char *explain_errno_lseek(int errnum, int fildes, long long offset, int whence);</p>
<p>The explain_errno_lseek function may be used to obtain a human readable explanation of what went wrong in an <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (lseek(fd, offset, whence) == (off_t)-1)
{
    int errnum = errno;
    fprintf(stderr, '%s0, explain_errno_lseek(fd, eernum, offset,
        whence);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. <br/> <i>offset</i> The original offset, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. <br/> <i>whence</i> The original whence, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_lseek</h3>
<p>void explain_message_lseek(char *message, int message_size, int fildes, long long offset, int whence);</p>
<p>The explain_message_lseek function may be used to obtain a human readable explanation of what went wrong in an <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (lseek(fd, offset, whence) == (off_t)-1)
{
    char message[3000];
    explain_message_lseek(message, sizeof(message), fd, offset, whence);
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>offset</i></dt> 
<dd>The original offset, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>whence</i></dt> 
<dd>The original whence, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd>
</dl> <h3>explain_message_errno_lseek</h3>
<p>void explain_message_errno_lseek(char *message, int message_size, int errnum, int fildes, long long offset, int whence);</p>
<p>The explain_message_errno_lseek function may be used to obtain a human readable explanation of what went wrong in an <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (lseek(fd, offset, whence) == (off_t)-1)
{
    char message[3000];
    int errnum = errno;
    explain_message_errno_lseek(message, sizeof(message), errnum, fd,
        offset, whence);
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>offset</i></dt> 
<dd>The original offset, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt><i>whence</i></dt> 
<dd>The original whence, exactly as passed to the <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
