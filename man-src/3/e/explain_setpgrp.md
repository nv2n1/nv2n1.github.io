---
title: "explain_setpgrp(3)"
name: "explain_setpgrp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_setpgrp/"
description: "explain_setpgrp – explain setpgrp(2) errors"
---

<p>explain_setpgrp – explain <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/setpgrp.h&gt;
const char *explain_setpgrp(pid_t pid, pid_t pgid);
const char *explain_errno_setpgrp(int errnum, pid_t pid, pid_t pgid);
void explain_message_setpgrp(char *message, int message_size, pid_t pid, pid_t pgid);
void explain_message_errno_setpgrp(char *message, int message_size, int errnum, pid_t pid, pid_t pgid);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</p>
<p><b>Note:</b> the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) function has two implementations. The System V version has no arguments, while the BSD version has two arguments. For simplicity of implementation, the argument list seen here includes the <i>pid</i> and <i>pgid</i> arguments.</p>
<p>The System V getpgid() semantics can be obtained by calling setpgrp(0, 0) on systems with the BSD version, and this is the API for libexplain, even on systems that do not use the BSD API.</p> <h3>explain_setpgrp</h3>
<p>const char *explain_setpgrp(pid_t pid, pid_t pgid);</p>
<p>The <b>explain_setpgrp</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>pid</i></dt> 
<dd>The original pid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt><i>pgid</i></dt> 
<dd>The original pgid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setpgrp(pid, pgid) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_setpgrp(pid, pgid));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setpgrp_or_die</i>(3) function.</p> <h3>explain_errno_setpgrp</h3>
<p>const char *explain_errno_setpgrp(int errnum, pid_t pid, pid_t pgid);</p>
<p>The <b>explain_errno_setpgrp</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pid</i></dt> 
<dd>The original pid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt><i>pgid</i></dt> 
<dd>The original pgid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setpgrp(pid, pgid) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_setpgrp(err, pid, pgid));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setpgrp_or_die</i>(3) function.</p> <h3>explain_message_setpgrp</h3>
<p>void explain_message_setpgrp(char *message, int message_size, pid_t pid, pid_t pgid);</p>
<p>The <b>explain_message_setpgrp</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>pid</i></dt> 
<dd>The original pid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt><i>pgid</i></dt> 
<dd>The original pgid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setpgrp(pid, pgid) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_setpgrp(message, sizeof(message), pid, pgid);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setpgrp_or_die</i>(3) function.</p> <h3>explain_message_errno_setpgrp</h3>
<p>void explain_message_errno_setpgrp(char *message, int message_size, int errnum, pid_t pid, pid_t pgid);</p>
<p>The <b>explain_message_errno_setpgrp</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>pid</i></dt> 
<dd>The original pid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt><i>pgid</i></dt> 
<dd>The original pgid, exactly as passed to the <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setpgrp(pid, pgid) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_setpgrp(message, sizeof(message), err, pid, pgid);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setpgrp_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2)</dt> 
<dd>set process group</dd> 
<dt><i>explain_setpgrp_or_die</i>(3)</dt> 
<dd>set process group and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2011 Peter Miller</p>
