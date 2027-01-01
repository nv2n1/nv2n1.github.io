---
title: "explain_sprintf(3)"
name: "explain_sprintf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_sprintf/"
description: "explain_sprintf – explain sprintf(3) errors"
---

<p>explain_sprintf – explain <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/sprintf.h&gt;
const char *explain_sprintf(char *data, const char *format, ...);
const char *explain_errno_sprintf(int errnum, char *data, const char *format, ...);
void explain_message_sprintf(char *message, int message_size, char *data, const char *format, ...);
void explain_message_errno_sprintf(char *message, int message_size, int errnum, char *data, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</p> <h3>explain_sprintf</h3>
<p>const char *explain_sprintf(char *data, const char *format, ...);</p>
<p>The <b>explain_sprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = EINVAL;
<br/>
int result = sprintf(data, format, ...);
<br/>
if (result &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_sprintf(data, format, ...));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_sprintf_or_die</i>(3) function.</p> <h3>explain_errno_sprintf</h3>
<p>const char *explain_errno_sprintf(int errnum, char *data, const char *format, ...);</p>
<p>The <b>explain_errno_sprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = EINVAL;
<br/>
int result = sprintf(data, format, ...);
<br/>
if (result &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_sprintf(err, data, format, ...));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_sprintf_or_die</i>(3) function.</p> <h3>explain_message_sprintf</h3>
<p>void explain_message_sprintf(char *message, int message_size, char *data, const char *format, ...);</p>
<p>The <b>explain_message_sprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = EINVAL;
<br/>
int result = sprintf(data, format, ...);
<br/>
if (result &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_sprintf(message, sizeof(message), data, format, ...);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_sprintf_or_die</i>(3) function.</p> <h3>explain_message_errno_sprintf</h3>
<p>void explain_message_errno_sprintf(char *message, int message_size, int errnum, char *data, const char *format, ...);</p>
<p>The <b>explain_message_errno_sprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = EINVAL;
<br/>
int result = sprintf(data, format, ...);
<br/>
if (result &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_sprintf(message, sizeof(message), err, data, format, ...);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_sprintf_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3)</dt> 
<dd>formatted output conversion</dd> 
<dt><i>explain_sprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p>
