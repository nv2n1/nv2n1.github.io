---
title: "explain_adjtime(3)"
name: "explain_adjtime"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_adjtime/"
description: "explain_adjtime – explain adjtime(2) errors"
---

<p>explain_adjtime – explain <a href="/docs/linux/man/2-adjtime/">adjtime</a>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/adjtime.h&gt;
const char *explain_adjtime(const struct timeval *delta, struct timeval *olddelta);
const char *explain_errno_adjtime(int errnum, const struct timeval *delta, struct timeval *olddelta);
void explain_message_adjtime(char *message, int message_size, const struct timeval *delta, struct timeval *olddelta);
void explain_message_errno_adjtime(char *message, int message_size, int errnum, const struct timeval *delta, struct timeval *olddelta);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</p> <h3>explain_adjtime</h3>
<p>const char *explain_adjtime(const struct timeval *delta, struct timeval *olddelta);</p>
<p>The <b>explain_adjtime</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>delta</i></dt> 
<dd>The original delta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt><i>olddelta</i></dt> 
<dd>The original olddelta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (adjtime(delta, olddelta) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_adjtime(delta, olddelta));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_adjtime_or_die</i>(3) function.</p> <h3>explain_errno_adjtime</h3>
<p>const char *explain_errno_adjtime(int errnum, const struct timeval *delta, struct timeval *olddelta);</p>
<p>The <b>explain_errno_adjtime</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>delta</i></dt> 
<dd>The original delta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt><i>olddelta</i></dt> 
<dd>The original olddelta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (adjtime(delta, olddelta) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_adjtime(err, delta, olddelta));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_adjtime_or_die</i>(3) function.</p> <h3>explain_message_adjtime</h3>
<p>void explain_message_adjtime(char *message, int message_size, const struct timeval *delta, struct timeval *olddelta);</p>
<p>The <b>explain_message_adjtime</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>delta</i></dt> 
<dd>The original delta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt><i>olddelta</i></dt> 
<dd>The original olddelta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (adjtime(delta, olddelta) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_adjtime(message, sizeof(message), delta, olddelta);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_adjtime_or_die</i>(3) function.</p> <h3>explain_message_errno_adjtime</h3>
<p>void explain_message_errno_adjtime(char *message, int message_size, int errnum, const struct timeval *delta, struct timeval *olddelta);</p>
<p>The <b>explain_message_errno_adjtime</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>delta</i></dt> 
<dd>The original delta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt><i>olddelta</i></dt> 
<dd>The original olddelta, exactly as passed to the <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (adjtime(delta, olddelta) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_adjtime(message, sizeof(message), err, delta, olddelta);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_adjtime_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2)</dt> 
<dd>smoothly tune kernel clock</dd> 
<dt><i>explain_adjtime_or_die</i>(3)</dt> 
<dd>smoothly tune kernel clock and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
