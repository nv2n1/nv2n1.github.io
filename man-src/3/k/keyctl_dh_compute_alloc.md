---
title: "keyctl_dh_compute_alloc(3)"
name: "keyctl_dh_compute_alloc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_dh_compute_alloc/"
description: "keyctl_dh_compute – Compute a Diffie-Hellman shared secret or public key keyctl_dh_compute_kdf – Derive key from a Diffie-Hellman shared secret"
---

<p>keyctl_dh_compute – Compute a Diffie-Hellman shared secret or public key <br/> keyctl_dh_compute_kdf - Derive key from a Diffie-Hellman shared secret</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_dh_compute(key_serial_t private, key_serial_t prime,
key_serial_t base, char *buffer, size_t buflen);
long keyctl_dh_compute_alloc(key_serial_t private,
key_serial_t prime, key_serial_t base, void **_buffer);
long keyctl_dh_compute_kdf(key_serial_t private, key_serial_t prime,
key_serial_t base, char *hashname, char *otherinfo,
size_t otherinfolen, char *buffer, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_dh_compute</b>() computes a Diffie-Hellman public key or shared secret. That computation is:</p>
<dl> 
 
<dd><i>base</i> ^ <i>private</i> ( mod <i>prime</i> )</dd>
</dl>
<p>When <i>base</i> is a key containing the shared generator value, the remote public key is computed. When <i>base</i> is a key containing the remote public key, the shared secret is computed.</p>
<p><i>base</i>, <i>private</i>, and <i>prime</i> must all refer to <b>user</b>-type keys containing the parameters for the computation. Each of these keys must grant the caller <b>read</b> permission in order for them to be used.</p>
<p><i>buffer</i> and <i>buflen</i> specify the buffer into which the computed result will be placed. <i>buflen</i> may be zero, in which case the buffer is not used and the minimum buffer length is fetched.</p>
<p><b>keyctl_dh_compute_alloc</b>() is similar to <b>keyctl_dh_compute</b>() except that it allocates a buffer big enough to hold the payload data and places the data in it. If successful, a pointer to the buffer is placed in <i>*_buffer</i>. The caller must free the buffer.</p>
<p><b>keyctl_dh_compute_kdf</b>() derives a key from a Diffie-Hellman shared secret according to the protocol specified in SP800-56A. The Diffie-Hellman computation is based on the same primitives as discussed for <b>keyctl_dh_compute</b>().</p>
<p>To implement the protocol of SP800-56A <i>base</i> is a key containing the remote public key to compute the Diffie-Hellman shared secret. That shared secret is post-processed with a key derivation function.</p>
<p>The <i>hashname</i> specifies the Linux kernel crypto API name for a hash that shall be used for the key derivation function, such as sha256. The <i>hashname</i> must be a NULL terminated string. See <i>/proc/crypto</i> for available hashes on the system.</p>
<p>Following the specification of SP800-56A section 5.8.1.2 the <i>otherinfo</i> parameter may be provided. The format of the OtherInfo field is defined by the caller. The caller may also specify NULL as a valid argument when no OtherInfo data shall be processed. The length of the <i>otherinfo</i> parameter is specified with <i>otherinfolen</i> and is restricted to a maximum length by the kernel.</p>
<p>The KDF returns the requested number of bytes specified with the <i>genlen</i> or the <i>buflen</i> parameter depending on the invoked function.</p>
<p><i>buffer</i> and <i>buflen</i> specify the buffer into which the computed result will be placed.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_dh_compute</b>() returns the amount of data placed into the buffer when <i>buflen</i> is non-zero. When <i>buflen</i> is zero, the minimum buffer length to hold the data is returned.</p>
<p>On success <b>keyctl_dh_compute_alloc</b>() returns the amount of data in the buffer.</p>
<p>On error, both functions set errno to an appropriate code and return the value <b>-1</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>One of the keys specified is invalid or not readable.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The buffer pointer is invalid or buflen is too small.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>One of the keys was not a valid user key.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>When using <b>keyctl_dh_compute_kdf</b>(), the size of either <i>otherinfolen</i> or <i>buflen</i> is too big.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <br/> <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <br/> <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <br/> <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
