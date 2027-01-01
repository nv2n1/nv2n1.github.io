---
title: "explain_fread(3)"
name: "explain_fread"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fread/"
description: "explain_fread – explain fread(3) errors"
---

<p>explain_fread – explain <a href="/docs/linux/man/3-fread/">fread</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fread.h&gt;
const char *explain_fread(void *ptr, size_t size, size_t nmemb, FILE *fp);
const char *explain_errno_fread(int errnum, void *ptr, size_t size, size_t nmemb, FILE *fp);
void explain_message_fread(char *message, int message_size, void *ptr, size_t size, size_t nmemb, FILE *fp);
void explain_message_errno_fread(char *message, int message_size, int errnum, void *ptr, size_t size, size_t nmemb, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</p> <h3>explain_fread</h3>
<p>const char *explain_fread(void *ptr, size_t size, size_t nmemb, FILE *fp);</p>
<p>The <b>explain_fread</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>size_t how_many = fread(ptr, size, nmemb, fp);
if (how_many == 0 &amp;&amp; ferror(fp))
{
    fprintf(stderr, &quot;%s\n&quot;, explain_fread(ptr, size, nmemb, fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>ptr</i></dt> 
<dd>The original ptr, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The original size, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>nmemb</i></dt> 
<dd>The original nmemb, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_errno_fread</h3>
<p>const char *explain_errno_fread(int errnum, void *ptr, size_t size, size_t nmemb, FILE *fp);</p>
<p>The <b>explain_errno_fread</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>size_t how_many = fread(ptr, size, nmemb, fp);
if (how_many == 0 &amp;&amp; ferror(fp))
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_fread(err, ptr, size, nmemb, fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>ptr</i></dt> 
<dd>The original ptr, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The original size, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>nmemb</i></dt> 
<dd>The original nmemb, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_fread</h3>
<p>void explain_message_fread(char *message, int message_size, void *ptr, size_t size, size_t nmemb, FILE *fp);</p>
<p>The <b>explain_message_fread</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>size_t how_many = fread(ptr, size, nmemb, fp);
if (how_many == 0 &amp;&amp; ferror(fp))
{
    char message[3000];
    explain_message_fread(message, sizeof(message), ptr, size, nmemb, fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>ptr</i></dt> 
<dd>The original ptr, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The original size, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>nmemb</i></dt> 
<dd>The original nmemb, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd>
</dl> <h3>explain_message_errno_fread</h3>
<p>void explain_message_errno_fread(char *message, int message_size, int errnum, void *ptr, size_t size, size_t nmemb, FILE *fp);</p>
<p>The <b>explain_message_errno_fread</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>size_t how_many = fread(ptr, size, nmemb, fp);
if (how_many == 0 &amp;&amp; ferror(fp))
{
    int err = errno;
    char message[3000];
    explain_message_errno_fread(message, sizeof(message), err,
        ptr, size, nmemb, fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>ptr</i></dt> 
<dd>The original ptr, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The original size, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>nmemb</i></dt> 
<dd>The original nmemb, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fread/">fread</a></i>(3)</dt> 
<dd>binary stream input</dd> 
<dt><i>explain_fread_or_die</i>(3)</dt> 
<dd>binary stream input and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
