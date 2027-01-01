---
title: "explain_fchownat(3)"
name: "explain_fchownat"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fchownat/"
description: "explain_fchownat – explain fchownat(2) errors"
---

<p>explain_fchownat – explain <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fchownat.h&gt;
const char *explain_fchownat(int dirfd, const char *pathname, int owner, int group, int flags);
const char *explain_errno_fchownat(int errnum, int dirfd, const char *pathname, int owner, int group, int flags);
void explain_message_fchownat(char *message, int message_size, int dirfd, const char *pathname, int owner, int group, int flags);
void explain_message_errno_fchownat(char *message, int message_size, int errnum, int dirfd, const char *pathname, int owner, int group, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations for errors returned by the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</p> <h3>explain_fchownat</h3>
<p>const char *explain_fchownat(int dirfd, const char *pathname, int owner, int group, int flags);</p>
<p>The <b>explain_fchownat</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>dirfd</i></dt> 
<dd>The original dirfd, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The original owner, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The original group, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (fchownat(dirfd, pathname, owner, group, flags) &lt; 0)</p><pre>{</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_fchownat(dirfd, pathname, owner, group, flags));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_fchownat_or_die</i>(3) function.</p> <h3>explain_errno_fchownat</h3>
<p>const char *explain_errno_fchownat(int errnum, int dirfd, const char *pathname, int owner, int group, int flags);</p>
<p>The <b>explain_errno_fchownat</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>dirfd</i></dt> 
<dd>The original dirfd, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The original owner, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The original group, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (fchownat(dirfd, pathname, owner, group, flags) &lt; 0)</p><pre>{
    int err = errno;</pre><p><br/>
fprintf(stderr, &quot;%s\n&quot;, explain_errno_fchownat(err, dirfd, pathname, owner, group, flags));
</p><pre>    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_fchownat_or_die</i>(3) function.</p> <h3>explain_message_fchownat</h3>
<p>void explain_message_fchownat(char *message, int message_size, int dirfd, const char *pathname, int owner, int group, int flags);</p>
<p>The <b>explain_message_fchownat</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>dirfd</i></dt> 
<dd>The original dirfd, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The original owner, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The original group, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (fchownat(dirfd, pathname, owner, group, flags) &lt; 0)</p><pre>{
    char message[3000];
</pre><p>explain_message_fchownat(message, sizeof(message), dirfd, pathname, owner, group, flags);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_fchownat_or_die</i>(3) function.</p> <h3>explain_message_errno_fchownat</h3>
<p>void explain_message_errno_fchownat(char *message, int message_size, int errnum, int dirfd, const char *pathname, int owner, int group, int flags);</p>
<p>The <b>explain_message_errno_fchownat</b> function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>dirfd</i></dt> 
<dd>The original dirfd, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The original pathname, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The original owner, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The original group, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The original flags, exactly as passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd>
</dl>
<p><b>Example:</b> This function is intended to be used in a fashion similar to the following example:</p>
<p><br/>
if (fchownat(dirfd, pathname, owner, group, flags) &lt; 0)</p><pre>{
    int err = errno;
    char message[3000];
</pre><p>explain_message_errno_fchownat(message, sizeof(message), err, dirfd, pathname, owner, group, flags);</p><pre>
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <p>The above code example is available pre-packaged as the <i>explain_fchownat_or_die</i>(3) function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2)</dt> 
<dd>change ownership of a file relative to a directory</dd> 
<dt><i>explain_fchownat_or_die</i>(3)</dt> 
<dd>change ownership of a file relative to a directory and report errors</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
