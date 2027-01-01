---
title: "keyctl_describe_alloc(3)"
name: "keyctl_describe_alloc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_describe_alloc/"
description: "keyctl_describe – describe a key"
---

<p>keyctl_describe – describe a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_describe(key_serial_t key, char *buffer,
size_tbuflen);
long keyctl_describe_alloc(key_serial_t key, char **_buffer);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_describe</b>() describes the attributes of a key as a NUL-terminated string.</p>
<p>The caller must have <b>view</b> permission on a key to be able to get a description of it.</p>
<p><i>buffer</i> and <i>buflen</i> specify the buffer into which the key description will be placed. If the buffer is too small, the full size of the description will be returned, and no copy will take place.</p>
<p><b>keyctl_describe_alloc</b>() is similar to <b>keyctl_describe</b>() except that it allocates a buffer big enough to hold the description and places the description in it. If successful, A pointer to the buffer is placed in <i>*_buffer</i>. The caller must free the buffer.</p>
<p>The description will be a string of format:</p>
<dl> 
 
<dd><b>“%s;%d;%d;%08x;%s”</b></dd>
</dl>
<p>where the arguments are: key type name, key UID, key GID, key permissions mask and key description.</p>
<p><b>NOTE!</b> The key description will not contain any semicolons, so that should be separated out by working backwards from the end of the string. This permits extra information to be inserted before it by later versions of the kernel simply by inserting more semicolon-terminated substrings.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_describe</b>() returns the amount of data placed into the buffer. If the buffer was too small, then the size of buffer required will be returned, but no data will be transferred. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p>
<p>On success <b>keyctl_describe_alloc</b>() returns the amount of data in the buffer, less the NUL terminator. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified had been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>viewable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
