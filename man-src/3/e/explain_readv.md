---
title: "explain_readv(3)"
name: "explain_readv"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_readv/"
description: "explain_readv – explain readv(2) errors"
---

<p>explain_readv – explain <a href="/docs/linux/man/2-readv/">readv</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/readv.h&gt;
const char *explain_readv(int fildes, const struct iovec *iov, int iovcnt);
const char *explain_errno_readv(int errnum, int fildes, const struct iovec *iov, int iovcnt);
void explain_message_readv(char *message, int message_size, int fildes, const struct iovec *iov, int iovcnt);
void explain_message_errno_readv(char *message, int message_size, int errnum, int fildes, const struct iovec *iov, int iovcnt);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</p> <h3>explain_readv</h3>
<p>const char *explain_readv(int fildes, const struct iovec *iov, int iovcnt);</p>
<p>The <b>explain_readv</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iov</i></dt> 
<dd>The original iov, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iovcnt</i></dt> 
<dd>The original iovcnt, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
ssize_t result = readv(fildes, iov, iovcnt);
<br/>
if (result &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_readv(fildes, iov, iovcnt));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_readv_or_die</i>(3) function.</p> <h3>explain_errno_readv</h3>
<p>const char *explain_errno_readv(int errnum, int fildes, const struct iovec *iov, int iovcnt);</p>
<p>The <b>explain_errno_readv</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iov</i></dt> 
<dd>The original iov, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iovcnt</i></dt> 
<dd>The original iovcnt, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
ssize_t result = readv(fildes, iov, iovcnt);
<br/>
if (result &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_readv(err, fildes, iov, iovcnt));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_readv_or_die</i>(3) function.</p> <h3>explain_message_readv</h3>
<p>void explain_message_readv(char *message, int message_size, int fildes, const struct iovec *iov, int iovcnt);</p>
<p>The <b>explain_message_readv</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iov</i></dt> 
<dd>The original iov, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iovcnt</i></dt> 
<dd>The original iovcnt, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
ssize_t result = readv(fildes, iov, iovcnt);
<br/>
if (result &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_readv(message, sizeof(message), fildes, iov, iovcnt);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_readv_or_die</i>(3) function.</p> <h3>explain_message_errno_readv</h3>
<p>void explain_message_errno_readv(char *message, int message_size, int errnum, int fildes, const struct iovec *iov, int iovcnt);</p>
<p>The <b>explain_message_errno_readv</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iov</i></dt> 
<dd>The original iov, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt><i>iovcnt</i></dt> 
<dd>The original iovcnt, exactly as passed to the <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
ssize_t result = readv(fildes, iov, iovcnt);
<br/>
if (result &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_readv(message, sizeof(message), err, fildes, iov, iovcnt);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_readv_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-readv/">readv</a></i>(2)</dt> 
<dd>read data into multiple buffers</dd> 
<dt><i>explain_readv_or_die</i>(3)</dt> 
<dd>read data into multiple buffers and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
