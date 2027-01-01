---
title: "explain_rename(3)"
name: "explain_rename"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_rename/"
description: "explain_rename – explain rename(2) errors"
---

<p>explain_rename – explain <a href="/docs/linux/man/2-rename/">rename</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/rename.h&gt;
const char *explain_rename(const char *oldpath, const char *newpath);
const char *explain_errno_rename(int errnum, const char *oldpath, const char *newpath);
void explain_message_rename(char *message, int message_size, const char *oldpath, const char *newpath);
void explain_message_errno_rename(char *message, int message_size, int errnum, const char *oldpath, const char *newpath);</code></pre><h2>DESCRIPTION</h2>
<p>The functions declared in the &lt;libexplain/rename.h&gt; include file may be used to explain errors returned by the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</p> <h3>explain_rename</h3>
<p>const char *explain_rename(const char *oldpath, const char *newpath);</p>
<p>The explain_rename function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (rename(oldpath, rewpath) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_rename(oldpath, newpath));
    exit(EXIT_FAILURE);
}
</pre> <dl> 
<dt><i>oldpath</i></dt> 
<dd>The original oldpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt><i>newpath</i></dt> 
<dd>The original newpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_rename</h3>
<p>const char *explain_errno_rename(int errnum, const char *oldpath, const char *newpath);</p>
<p>The explain_errno_rename function is used to obtain an explanation of an error returned by the <a href="/docs/linux/man/2-rename/">rename</a>(2) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (rename(oldpath, newpath) &lt; 0)
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_rename(err, oldpath,
        newpath));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>oldpath</i></dt> 
<dd>The original oldpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt><i>newpath</i></dt> 
<dd>The original newpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_rename</h3>
<p>void explain_message_rename(char *message, int message_size, const char *oldpath, const char *newpath);</p>
<p>The explain_message_rename function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (rename(oldpath, newpath) &lt; 0)
{
    char message[3000];
    explain_message_rename(message, sizeof(message), oldpath,
        newpath);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe, if the buffer is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>oldpath</i></dt> 
<dd>The original oldpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt><i>newpath</i></dt> 
<dd>The original newpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd>
</dl> <h3>explain_message_errno_rename</h3>
<p>void explain_message_errno_rename(char *message, int message_size, int errnum, const char *oldpath, const char *newpath);</p>
<p>The explain_message_errno_rename function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (rename(oldpath, newpath) &lt; 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_rename(message, sizeof(message), err,
        oldpath, newpath);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}
</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe, given a thread safe buffer.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>oldpath</i></dt> 
<dd>The original oldpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt><i>newpath</i></dt> 
<dd>The original newpath, exactly as passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
