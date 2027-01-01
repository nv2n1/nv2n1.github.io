---
title: "explain_freopen(3)"
name: "explain_freopen"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_freopen/"
description: "explain_freopen – explain freopen(3) errors"
---

<p>explain_freopen – explain <a href="/docs/linux/man/3-freopen/">freopen</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/freopen.h&gt;
const char *explain_freopen(const char *pathname, const char *flags, FILE *fp);
const char *explain_errno_freopen(int errnum, const char *pathname, const char *flags, FILE *fp);
void explain_message_freopen(char *message, int message_size, const char *pathname, const char *flags, FILE *fp);
void explain_message_errno_freopen(char *message, int message_size, int errnum, const char *pathname, const char *flags, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) errors.</p> <h3>explain_freopen</h3>
<p>const char *explain_freopen(const char *pathname, const char *flags, FILE *fp);</p>
<p>The explain_freopen function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (!freopen(pathname, flags, fp))
{
    fprintf(stderr, '%s0, explain_freopen(pathname, flags, fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_freopen</h3>
<p>const char *explain_errno_freopen(int errnum, const char *pathname, const char *flags, FILE *fp);</p>
<p>The explain_errno_freopen function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (freopen(pathname, flags, fp))
{
    int err = errno;
    fprintf(stderr, '%s0, explain_errno_freopen(err, pathname,
        flags, fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_freopen</h3>
<p>void explain_message_freopen(char *message, int message_size, const char *pathname, const char *flags, FILE *fp);</p>
<p>The explain_message_freopen function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (!freopen(pathname, flags, fp))
{
    char message[3000];
    explain_message_freopen(message, sizeof(message), pathname, flags,
        fp);
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd>
</dl> <h3>explain_message_errno_freopen</h3>
<p>void explain_message_errno_freopen(char *message, int message_size, int errnum, const char *pathname, const char *flags, FILE *fp);</p>
<p>The explain_message_errno_freopen function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (!freopen(pathname, flags, fp))
{
    int err = errno;
    char message[3000];
    explain_message_errno_freopen(message, sizeof(message), err,
        pathname, flags, fp);
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
