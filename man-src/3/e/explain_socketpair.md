---
title: "explain_socketpair(3)"
name: "explain_socketpair"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_socketpair/"
description: "explain_socketpair – explain socketpair(2) errors"
---

<p>explain_socketpair – explain <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/socketpair.h&gt;
const char *explain_socketpair(int domain, int type, int protocol, int *sv);
const char *explain_errno_socketpair(int errnum, int domain, int type, int protocol, int *sv);
void explain_message_socketpair(char *message, int message_size, int domain, int type, int protocol, int *sv);
void explain_message_errno_socketpair(char *message, int message_size, int errnum, int domain, int type, int protocol, int *sv);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</p> <h3>explain_socketpair</h3>
<p>const char *explain_socketpair(int domain, int type, int protocol, int *sv);</p>
<p>The <b>explain_socketpair</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>domain</i></dt> 
<dd>The original domain, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>type</i></dt> 
<dd>The original type, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>protocol</i></dt> 
<dd>The original protocol, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>sv</i></dt> 
<dd>The original sv, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (socketpair(domain, type, protocol, sv) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_socketpair(domain, type, protocol, sv));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_socketpair_or_die</i>(3) function.</p> <h3>explain_errno_socketpair</h3>
<p>const char *explain_errno_socketpair(int errnum, int domain, int type, int protocol, int *sv);</p>
<p>The <b>explain_errno_socketpair</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>domain</i></dt> 
<dd>The original domain, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>type</i></dt> 
<dd>The original type, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>protocol</i></dt> 
<dd>The original protocol, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>sv</i></dt> 
<dd>The original sv, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (socketpair(domain, type, protocol, sv) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_socketpair(err, domain, type, protocol, sv));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_socketpair_or_die</i>(3) function.</p> <h3>explain_message_socketpair</h3>
<p>void explain_message_socketpair(char *message, int message_size, int domain, int type, int protocol, int *sv);</p>
<p>The <b>explain_message_socketpair</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>domain</i></dt> 
<dd>The original domain, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>type</i></dt> 
<dd>The original type, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>protocol</i></dt> 
<dd>The original protocol, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>sv</i></dt> 
<dd>The original sv, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (socketpair(domain, type, protocol, sv) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_socketpair(message, sizeof(message), domain, type, protocol, sv);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_socketpair_or_die</i>(3) function.</p> <h3>explain_message_errno_socketpair</h3>
<p>void explain_message_errno_socketpair(char *message, int message_size, int errnum, int domain, int type, int protocol, int *sv);</p>
<p>The <b>explain_message_errno_socketpair</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>domain</i></dt> 
<dd>The original domain, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>type</i></dt> 
<dd>The original type, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>protocol</i></dt> 
<dd>The original protocol, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt><i>sv</i></dt> 
<dd>The original sv, exactly as passed to the <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (socketpair(domain, type, protocol, sv) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_socketpair(message, sizeof(message), err, domain, type, protocol, sv);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_socketpair_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2)</dt> 
<dd>create a pair of connected sockets</dd> 
<dt><i>explain_socketpair_or_die</i>(3)</dt> 
<dd>create a pair of connected sockets and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p>
