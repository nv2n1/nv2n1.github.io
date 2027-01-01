---
title: "explain_vsnprintf(3)"
name: "explain_vsnprintf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_vsnprintf/"
description: "explain_vsnprintf – explain vsnprintf(3) errors"
---

<p>explain_vsnprintf – explain <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/vsnprintf.h&gt;
const char *explain_vsnprintf(char *data, size_t data_size, const char *format, va_list ap);
const char *explain_errno_vsnprintf(int errnum, char *data, size_t data_size, const char *format, va_list ap);
void explain_message_vsnprintf(char *message, int message_size, char *data, size_t data_size, const char *format, va_list ap);
void explain_message_errno_vsnprintf(char *message, int message_size, int errnum, char *data, size_t data_size, const char *format, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</p> <h3>explain_vsnprintf</h3>
<p>const char *explain_vsnprintf(char *data, size_t data_size, const char *format, va_list ap);</p>
<p>The <b>explain_vsnprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>ap</i></dt> 
<dd>The original ap, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = 0;
<br/>
int result = vsnprintf(data, data_size, format, ap);
<br/>
if (result &lt; 0 &amp;&amp; errno != 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_vsnprintf(data, data_size, format, ap));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_vsnprintf_or_die</i>(3) function.</p> <h3>explain_errno_vsnprintf</h3>
<p>const char *explain_errno_vsnprintf(int errnum, char *data, size_t data_size, const char *format, va_list ap);</p>
<p>The <b>explain_errno_vsnprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>ap</i></dt> 
<dd>The original ap, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = 0;
<br/>
int result = vsnprintf(data, data_size, format, ap);
<br/>
if (result &lt; 0 &amp;&amp; errno != 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_vsnprintf(err, data, data_size, format, ap));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_vsnprintf_or_die</i>(3) function.</p> <h3>explain_message_vsnprintf</h3>
<p>void explain_message_vsnprintf(char *message, int message_size, char *data, size_t data_size, const char *format, va_list ap);</p>
<p>The <b>explain_message_vsnprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>ap</i></dt> 
<dd>The original ap, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = 0;
<br/>
int result = vsnprintf(data, data_size, format, ap);
<br/>
if (result &lt; 0 &amp;&amp; errno != 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_vsnprintf(message, sizeof(message), data, data_size, format, ap);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_vsnprintf_or_die</i>(3) function.</p> <h3>explain_message_errno_vsnprintf</h3>
<p>void explain_message_errno_vsnprintf(char *message, int message_size, int errnum, char *data, size_t data_size, const char *format, va_list ap);</p>
<p>The <b>explain_message_errno_vsnprintf</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The original data_size, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>format</i></dt> 
<dd>The original format, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd> 
<dt><i>ap</i></dt> 
<dd>The original ap, exactly as passed to the <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p>errno = 0;
<br/>
int result = vsnprintf(data, data_size, format, ap);
<br/>
if (result &lt; 0 &amp;&amp; errno != 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_vsnprintf(message, sizeof(message), err, data, data_size, format, ap);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_vsnprintf_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3)</dt> 
<dd>formatted output conversion</dd> 
<dt><i>explain_vsnprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p>
