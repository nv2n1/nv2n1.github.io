---
title: "explain_setregid(3)"
name: "explain_setregid"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_setregid/"
description: "explain_setregid – explain setregid(2) errors"
---

<p>explain_setregid – explain <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/setregid.h&gt;
const char *explain_setregid(gid_t rgid, gid_t egid);
const char *explain_errno_setregid(int errnum, gid_t rgid, gid_t egid);
void explain_message_setregid(char *message, int message_size, gid_t rgid, gid_t egid);
void explain_message_errno_setregid(char *message, int message_size, int errnum, gid_t rgid, gid_t egid);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</p> <h3>explain_setregid</h3>
<p>const char *explain_setregid(gid_t rgid, gid_t egid);</p>
<p>The <b>explain_setregid</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>rgid</i></dt> 
<dd>The original rgid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt><i>egid</i></dt> 
<dd>The original egid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setregid(rgid, egid) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_setregid(rgid, egid));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setregid_or_die</i>(3) function.</p> <h3>explain_errno_setregid</h3>
<p>const char *explain_errno_setregid(int errnum, gid_t rgid, gid_t egid);</p>
<p>The <b>explain_errno_setregid</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>rgid</i></dt> 
<dd>The original rgid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt><i>egid</i></dt> 
<dd>The original egid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setregid(rgid, egid) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_setregid(err, rgid, egid));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setregid_or_die</i>(3) function.</p> <h3>explain_message_setregid</h3>
<p>void explain_message_setregid(char *message, int message_size, gid_t rgid, gid_t egid);</p>
<p>The <b>explain_message_setregid</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>rgid</i></dt> 
<dd>The original rgid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt><i>egid</i></dt> 
<dd>The original egid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setregid(rgid, egid) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_setregid(message, sizeof(message), rgid, egid);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setregid_or_die</i>(3) function.</p> <h3>explain_message_errno_setregid</h3>
<p>void explain_message_errno_setregid(char *message, int message_size, int errnum, gid_t rgid, gid_t egid);</p>
<p>The <b>explain_message_errno_setregid</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>rgid</i></dt> 
<dd>The original rgid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt><i>egid</i></dt> 
<dd>The original egid, exactly as passed to the <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (setregid(rgid, egid) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_setregid(message, sizeof(message), err, rgid, egid);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_setregid_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2)</dt> 
<dd>set real and/or effective group ID</dd> 
<dt><i>explain_setregid_or_die</i>(3)</dt> 
<dd>set real and/or effective group ID and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2012 Peter Miller</p>
