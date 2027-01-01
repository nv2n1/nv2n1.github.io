---
title: "keyctl_read_alloc(3)"
name: "keyctl_read_alloc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_read_alloc/"
description: "keyctl_read – read a key"
---

<p>keyctl_read – read a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_read(key_serial_t key, char *buffer, size_t buflen);
long keyctl_read_alloc(key_serial_t key, void **_buffer);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_read</b>() reads the payload of a key if the key type supports it.</p>
<p>The caller must have <b>read</b> permission on a key to be able to read it.</p>
<p><i>buffer</i> and <i>buflen</i> specify the buffer into which the payload data will be placed. If the buffer is too small, then the full size of the payload will be returned, and the contents of the buffer may be overwritten in some undefined way.</p>
<p><b>keyctl_read_alloc</b>() is similar to <b>keyctl_read</b>() except that it allocates a buffer big enough to hold the payload data and places the data in it. If successful, a pointer to the buffer is placed in <i>*_buffer</i>. The caller must free the buffer.</p>
<p><b>keyctl_read_alloc</b>() adds a NUL character after the data it retrieves, though this is not counted in the size value it returns.</p> <h2>READING KEYRINGS</h2>
<p>This call can be used to list the contents of a keyring. The data is presented to the user as an array of <b>key_serial_t</b> values, each of which corresponds to a key to which the keyring holds a link.</p>
<p>The size of the keyring will be sizeof(key_serial_t) multiplied by the number of keys. The size of key_serial_t is invariant across different word sizes, though the byte-ordering is as appropriate for the kernel.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_read</b>() returns the amount of data placed into the buffer. If the buffer was too small, then the size of buffer required will be returned, and the contents of the buffer may have been overwritten in some undefined way.</p>
<p>On success <b>keyctl_read_alloc</b>() returns the amount of data in the buffer.</p>
<p>On error, both functions set <i>errno</i> to an appropriate code and return the value <b>-1</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified had been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>readable</b> by the calling process.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The key type does not support reading of the payload data.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
