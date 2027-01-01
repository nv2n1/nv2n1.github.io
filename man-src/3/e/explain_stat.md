---
title: "explain_stat(3)"
name: "explain_stat"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_stat/"
description: "explain_stat – explain stat(2) errors"
---

<p>explain_stat – explain <a href="/docs/linux/man/2-stat/">stat</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/stat.h&gt;
const char *explain_stat(const char *pathname, const struct stat *buf);
void explain_message_stat(char *message, int message_size, const char *pathname, const struct stat *buf);
const char *explain_errno_stat(int errnum, const char *pathname, const struct stat *buf);
void explain_message_errno_stat(char *message, int message_size, int errnum, const char *pathname, const struct stat *buf);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) errors .</p> <h3>explain_errno_stat</h3>
<p>const char *explain_errno_stat(int errnum, const char *pathname, const struct stat *buf);</p>
<p>The explain_errno_stat function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (stat(pathname, &amp;buf) &lt; 0)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_stat(err, pathname, &amp;buf));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt><i>buf</i></dt> 
<dd>The original buf, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_errno_stat</h3>
<p>void explain_message_errno_stat(char *message, int message_size, int errnum, const char *pathname, const struct stat *buf);</p>
<p>The explain_message_errno_stat function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (stat(pathname, &amp;buf) &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_stat(message, sizeof(message), err,
        pathname, &amp;buf);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt><i>buf</i></dt> 
<dd>The original buf, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd>
</dl> <h3>explain_message_stat</h3>
<p>void explain_message_stat(char *message, int message_size, const char *pathname, const struct stat *buf);</p>
<p>The explain_message_stat function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (stat(pathname, &amp;buf) &lt; 0)
{
    char message[3000];
    explain_message_stat(message, sizeof(message), pathname, &amp;buf);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt><i>buf</i></dt> 
<dd>The original buf, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd>
</dl> <h3>explain_stat</h3>
<p>const char *explain_stat(const char *pathname, const struct stat * buf);</p>
<p>The explain_stat function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (stat(pathname, &amp;buf) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_stat(pathname, &amp;buf));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt><i>buf</i></dt> 
<dd>The original buf, exactly as passed to the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
