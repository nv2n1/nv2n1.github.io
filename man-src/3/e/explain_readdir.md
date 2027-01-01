---
title: "explain_readdir(3)"
name: "explain_readdir"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_readdir/"
description: "explain_readdir – explain readdir(2) errors"
---

<p>explain_readdir – explain <a href="/docs/linux/man/2-readdir/">readdir</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/readdir.h&gt;
const char *explain_readdir(DIR *dir);
const char *explain_errno_readdir(int errnum, DIR *dir);
void explain_message_readdir(char *message, int message_size, DIR *dir);
void explain_message_errno_readdir(char *message, int message_size, int errnum, DIR *dir);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call.</p> <h3>explain_readdir</h3>
<p>const char *explain_readdir(DIR *dir);</p>
<p>The <b>explain_readdir</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>errno = 0;
struct dirent *dep = readdir(dir);
if (!dep &amp;&amp; errno != 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_readdir(dir));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>dir</i></dt> 
<dd>The original dir, exactly as passed to the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_readdir</h3>
<p>const char *explain_errno_readdir(int errnum, DIR *dir);</p>
<p>The <b>explain_errno_readdir</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>errno = 0;
struct dirent *dep = readdir(dir);
int err = errno;
if (!dep &amp;&amp; errno != 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_readdir(err, dir));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>dir</i></dt> 
<dd>The original dir, exactly as passed to the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_readdir</h3>
<p>void explain_message_readdir(char *message, int message_size, DIR *dir);</p>
<p>The <b>explain_message_readdir</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>errno = 0;
struct dirent *dep = readdir(dir);
if (!dep &amp;&amp; errno != 0)
{
    char message[3000];
    explain_message_readdir(message, sizeof(message), dir);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>dir</i></dt> 
<dd>The original dir, exactly as passed to the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call.</dd>
</dl> <h3>explain_message_errno_readdir</h3>
<p>void explain_message_errno_readdir(char *message, int message_size, int errnum, DIR *dir);</p>
<p>The <b>explain_message_errno_readdir</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>errno = 0;
struct dirent *dep = readdir(dir);
int err = errno;
if (!dep &amp;&amp; errno != 0)
{
    char message[3000];
    explain_message_errno_readdir(message, sizeof(message), err, dir);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>dir</i></dt> 
<dd>The original dir, exactly as passed to the <i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-readdir/">readdir</a></i>(2)</dt> 
<dd>read directory entry</dd> 
<dt><i>explain_readdir_or_die</i>(3)</dt> 
<dd>read directory entry and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
