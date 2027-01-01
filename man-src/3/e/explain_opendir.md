---
title: "explain_opendir(3)"
name: "explain_opendir"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_opendir/"
description: "explain_opendir – explain opendir(3) errors"
---

<p>explain_opendir – explain <a href="/docs/linux/man/3-opendir/">opendir</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>const char *explain_opendir(const char *pathname);
const char *explain_errno_opendir(int errnum, const char *pathname); int errnum, const char *pathname);
void explain_message_opendir(char *message, int message_size,
void explain_message_errno_opendir(char *message, int message_size, const char *pathname);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to explain <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) errors.</p> <h3>explain_opendir</h3>
<p>const char *explain_opendir(const char *pathname);</p>
<p>The explain_opendir function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>DIR *dp = opendir(pathname);
if (!dp)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_opendir(pathname));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_opendir</h3>
<p>const char *explain_errno_opendir(int errnum, const char *pathname); int errnum, const char *pathname);</p>
<p>The explain_errno_opendir function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>DIR *dp = opendir(pathname);
if (!dp)
{
    int errnum = errno;
    const char *message = explain_errno_opendir(errnum, pathname);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_opendir</h3>
<p>void explain_message_opendir(char *message, int message_size, const char *pathname);</p>
<p>The explain_message_opendir function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>DIR *dp = opendir(pathname);
if (!dp)
{
    char message[3000];
    explain_message_opendir(message, sizeof(message), pathname);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}
</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe if the buffer is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) system call.</dd>
</dl> <h3>explain_message_errno_opendir</h3>
<p>void explain_message_errno_opendir(char *message, int message_size, const char *pathname);</p>
<p>The explain_message_errno_opendir function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>DIR *dp = opendir(pathname);
if (!dp);
{
    int err = errno;
    char message[3000];
    explain_message_errno_opendir(message, sizeof(message), err,
        pathname);
    fprintf(stderr, '%s\n', message);
    exit(EXIT_FAILURE);
}
</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe if the buffer is thread safe. <br/> <i>message_size</i> The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) system call.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
