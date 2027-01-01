---
title: "explain_getaddrinfo(3)"
name: "explain_getaddrinfo"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getaddrinfo/"
description: "explain_getaddrinfo – explain getaddrinfo(3) errors"
---

<p>explain_getaddrinfo – explain <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getaddrinfo.h&gt;
const char *explain_errcode_getaddrinfo(int errnum, const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);
void explain_message_errcode_getaddrinfo(char *message, int message_size, int errnum, const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</p> <h3>explain_errcode_getaddrinfo</h3>
<p>const char *explain_errcode_getaddrinfo(int errnum, const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);</p>
<p>The <b>explain_errcode_getaddrinfo</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call. The least the message will contain is the value of gai_strerror(errcode), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int errcode = getaddrinfo(node, service, hints, res);
if (errncode == GAI_SYSTEM)
    errcode = errno;
if (errcode)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_errcode_getaddrinfo(errcode,
        node, service, hints, res));
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available as the <i>explain_getaddrinfo_or_die</i>(3) function.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>node</i></dt> 
<dd>The original node, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>service</i></dt> 
<dd>The original service, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>hints</i></dt> 
<dd>The original hints, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>res</i></dt> 
<dd>The original res, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p> <h3>explain_message_errno_getaddrinfo</h3>
<p>void explain_message_errno_getaddrinfo(char *message, int message_size, int errnum, const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);</p>
<p>The <b>explain_message_errno_getaddrinfo</b> function may be used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int errcode = getaddrinfo(node, service, hints, res);
if (errnode == EAI_SYSTEM)
    errcode = errno;
if (errcode)
{
    char message[3000];
    explain_message_errcode_getaddrinfo(message, sizeof(message),
        errcode, node, service, hints, res);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre‐packaged as the <i>explain_getaddrinfo_or_die</i>(3) function.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>node</i></dt> 
<dd>The original node, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>service</i></dt> 
<dd>The original service, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>hints</i></dt> 
<dd>The original hints, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>res</i></dt> 
<dd>The original res, exactly as passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3)</dt> 
<dd>network address and</dd> 
<dt><i>explain_getaddrinfo_or_die</i>(3)</dt> 
<dd>network address and and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
