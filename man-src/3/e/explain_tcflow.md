---
title: "explain_tcflow(3)"
name: "explain_tcflow"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_tcflow/"
description: "explain_tcflow – explain tcflow(3) errors"
---

<p>explain_tcflow – explain <a href="/docs/linux/man/3-tcflow/">tcflow</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/tcflow.h&gt;
const char *explain_tcflow(int fildes, int action);
const char *explain_errno_tcflow(int errnum, int fildes, int action);
void explain_message_tcflow(char *message, int message_size, int fildes, int action);
void explain_message_errno_tcflow(char *message, int message_size, int errnum, int fildes, int action);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</p> <h3>explain_tcflow</h3>
<p>const char *explain_tcflow(int fildes, int action);</p>
<p>The <b>explain_tcflow</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt><i>action</i></dt> 
<dd>The original action, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (tcflow(fildes, action) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_tcflow(fildes, action));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_tcflow_or_die</i>(3) function.</p> <h3>explain_errno_tcflow</h3>
<p>const char *explain_errno_tcflow(int errnum, int fildes, int action);</p>
<p>The <b>explain_errno_tcflow</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt><i>action</i></dt> 
<dd>The original action, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (tcflow(fildes, action) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_tcflow(err, fildes, action));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_tcflow_or_die</i>(3) function.</p> <h3>explain_message_tcflow</h3>
<p>void explain_message_tcflow(char *message, int message_size, int fildes, int action);</p>
<p>The <b>explain_message_tcflow</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt><i>action</i></dt> 
<dd>The original action, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (tcflow(fildes, action) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_tcflow(message, sizeof(message), fildes, action);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_tcflow_or_die</i>(3) function.</p> <h3>explain_message_errno_tcflow</h3>
<p>void explain_message_errno_tcflow(char *message, int message_size, int errnum, int fildes, int action);</p>
<p>The <b>explain_message_errno_tcflow</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fildes</i></dt> 
<dd>The original fildes, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt><i>action</i></dt> 
<dd>The original action, exactly as passed to the <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (tcflow(fildes, action) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_tcflow(message, sizeof(message), err, fildes, action);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_tcflow_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3)</dt> 
<dd>terminal flow control</dd> 
<dt><i>explain_tcflow_or_die</i>(3)</dt> 
<dd>terminal flow control and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
