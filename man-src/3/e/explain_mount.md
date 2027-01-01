---
title: "explain_mount(3)"
name: "explain_mount"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_mount/"
description: "explain_mount – explain mount(2) errors"
---

<p>explain_mount – explain <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/mount.h&gt;
const char *explain_mount(const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);
const char *explain_errno_mount(int errnum, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);
void explain_message_mount(char *message, int message_size, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);
void explain_message_errno_mount(char *message, int message_size, int errnum, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</p> <h3>explain_mount</h3>
<p>const char *explain_mount(const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);</p>
<p>The <b>explain_mount</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>source</i></dt> 
<dd>The original source, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>target</i></dt> 
<dd>The original target, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>file_systems_type</i></dt> 
<dd>The original file_systems_type, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (mount(source, target, file_systems_type, flags, data) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_mount(source, target, file_systems_type, flags, data));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_mount_or_die</i>(3) function.</p> <h3>explain_errno_mount</h3>
<p>const char *explain_errno_mount(int errnum, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);</p>
<p>The <b>explain_errno_mount</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>source</i></dt> 
<dd>The original source, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>target</i></dt> 
<dd>The original target, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>file_systems_type</i></dt> 
<dd>The original file_systems_type, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (mount(source, target, file_systems_type, flags, data) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_mount(err, source, target, file_systems_type, flags, data));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_mount_or_die</i>(3) function.</p> <h3>explain_message_mount</h3>
<p>void explain_message_mount(char *message, int message_size, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);</p>
<p>The <b>explain_message_mount</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>source</i></dt> 
<dd>The original source, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>target</i></dt> 
<dd>The original target, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>file_systems_type</i></dt> 
<dd>The original file_systems_type, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (mount(source, target, file_systems_type, flags, data) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_mount(message, sizeof(message), source, target, file_systems_type, flags, data);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_mount_or_die</i>(3) function.</p> <h3>explain_message_errno_mount</h3>
<p>void explain_message_errno_mount(char *message, int message_size, int errnum, const char *source, const char *target, const char *file_systems_type, unsigned long flags, const void *data);</p>
<p>The <b>explain_message_errno_mount</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>source</i></dt> 
<dd>The original source, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>target</i></dt> 
<dd>The original target, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>file_systems_type</i></dt> 
<dd>The original file_systems_type, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The original data, exactly as passed to the <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (mount(source, target, file_systems_type, flags, data) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_mount(message, sizeof(message), err, source, target, file_systems_type, flags, data);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_mount_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-mount/">mount</a></i>(2)</dt> 
<dd>mount file system</dd> 
<dt><i>explain_mount_or_die</i>(3)</dt> 
<dd>mount file system and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
