---
title: "explain_fclose(3)"
name: "explain_fclose"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fclose/"
description: "explain_fclose – explain fclose(3) errors"
---

<p>explain_fclose – explain <a href="/docs/linux/man/3-fclose/">fclose</a>(3) errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fclose.h&gt;
const char *explain_fclose(FILE *fp);
const char *explain_errno_fclose(int errnum, FILE *fp);
void explain_message_fclose(char *message, int message_size, FILE *fp);
void explain_message_errno_fclose(char *message, int message_size, int errnum, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to obtain explanations of <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) errors.</p> <h3>explain_fclose</h3>
<p>const char *explain_fclose(FILE * fp);</p>
<p>The explain_fclose function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (fclose(fp))
{
    fprintf(stderr, &quot;%s\n&quot;, explain_fclose(fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Note:</b> This function may be of little diagnostic value, because libc may have destroyed any useful context, leaving nothing for libexplain to work with (this is true of glibc in particular). For files that are open for writing, you will obtain more useful information by first calling <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3), as in the following example</p> <pre>if (fflush(fp))
{
    fprintf(stderr, &quot;%s\n&quot;, explain_fflush(fp));
    exit(EXIT_FAILURE);
}
if (fclose(fp))
{
    fprintf(stderr, &quot;%s\n&quot;, explain_fclose(fp));
    exit(EXIT_FAILURE);
}</pre> <h3>explain_errno_fclose</h3>
<p>const char *explain_errno_fclose(int errnum, FILE * fp);</p>
<p>The explain_errno_fclose function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (fclose(fp))
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_fclose(err, fp));
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.</dd>
</dl>
<p><b>Note:</b> This function is <b>not</b> thread safe, because it shares a return buffer across all threads, and many other functions in this library.</p>
<p><b>Note:</b> This function may be of little diagnostic value, because libc may have destroyed any useful context, leaving nothing for libexplain to work with (this is true of glibc in particular). For files that are open for writing, you will obtain more useful information by first calling <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3), as in the following example</p> <pre>if (fflush(fp))
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_fflush(err, fp));
    exit(EXIT_FAILURE);
}
if (fclose(fp))
{
    int err = errno;
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_fclose(err, fp));
    exit(EXIT_FAILURE);
}</pre> <h3>explain_message_fclose</h3>
<p>void explain_message_fclose(char *message, int message_size, FILE *fp);</p>
<p>The explain_message_fclose function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) function. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>The <i>errno</i> global variable will be used to obtain the error value to be decoded.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>if (fclose(fp))
{
    char message[3000];
    explain_message_fclose(message, sizeof(message), fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fclose/">fclose</a>(3)</i> system call.</dd>
</dl>
<p><b>Note:</b> This function may be of little diagnostic value, because libc may have destroyed any useful context, leaving nothing for libexplain to work with (this is true of glibc in particular). For files that are open for writing, you will obtain more useful information by first calling <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3), as in the following example</p> <pre>if (fflush(fp))
{
    char message[3000];
    explain_message_fflush(message, sizeof(message), fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}
if (fclose(fp))
{
    char message[3000];
    explain_message_fclose(message, sizeof(message), fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <h3>explain_message_errno_fclose</h3>
<p>void explain_message_errno_fclose(char *message, int message_size, int errnum, FILE *fp);</p>
<p>The explain_message_errno_fclose function is used to obtain an explanation of an error returned by the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) function. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.</p>
<p>This function is intended to be used in a fashion similar to the following exameple:</p> <pre>if (fclose(fp))
{
    int err = errno;
    char message[3000];
    explain_message_errno_fclose(message, sizeof(message),
        err, fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <dl> 
<dt><i>message</i></dt> 
<dd>The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.</dd> 
<dt><i>message_size</i></dt> 
<dd>The size in bytes of the location in which to store the returned message.</dd> 
<dt><i>errnum</i></dt> 
<dd>The error value to be decoded, usually obtained from the <i>errno</i> global variable just before this function is called. This is necessary if you need to call <b>any</b> code between the system call to be explained and this function, because many libc functions will alter the value of <i>errno</i>.</dd> 
<dt><i>fp</i></dt> 
<dd>The original fp, exactly as passed to the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) system call.</dd>
</dl>
<p><b>Note:</b> This function may be of little diagnostic value, because libc may have destroyed any useful context, leaving nothing for libexplain to work with (this is true of glibc in particular). For files that are open for writing, you will obtain more useful information by first calling <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3), as in the following example</p> <pre>if (fflush(fp))
{
    int err = errno;
    char message[3000];
    explain_message_errno_fflush(message, sizeof(message),
        err, fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}
if (fclose(fp))
{
    int err = errno;
    char message[3000];
    explain_message_errno_fclose(message, sizeof(message),
        err, fp);
    fprintf(stderr, &quot;%s\n&quot;, message);
    exit(EXIT_FAILURE);
}</pre> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
