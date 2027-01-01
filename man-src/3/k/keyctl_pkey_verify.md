---
title: "keyctl_pkey_verify(3)"
name: "keyctl_pkey_verify"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_pkey_verify/"
description: "keyctl_pkey_sign, keyctl_pkey_verify – Generate and verify signatures"
---

<p>keyctl_pkey_sign, keyctl_pkey_verify – Generate and verify signatures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_pkey_sign(key_serial_t key, const char *info,
                      const void *data, size_t data_len,
                      void *sig, size_t sig_len);
long keyctl_pkey_verify(key_serial_t key, const char *info,
                        const void *data, size_t data_len,
                        const void *sig, size_t sig_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_pkey_sign</b>() asks the kernel to use the crypto data attached to a key to generate a detached signature for a blob of data. Note that this may involve calling out to cryptographic hardware.</p>
<p><b>keyctl_pkey_verify</b>() asks the kernel to use the key to generate a verify the signature against the same blob of data. This may also involve calling out to cryptographic hardware.</p>
<p>The caller must have <b>search</b> permission on a key to be able to perform either operation.</p>
<p>When invoking the function, <i>key</i> indicates the key that will provide the cryptographic material and <i>info</i> points to a space- or tab-separated string of &quot;key[=value]&quot; parameters that indicate things like encoding forms and passwords to unlock the key; see <a href="/docs/linux/man/7-asymmetric-key/">asymmetric-key</a>(7) for more information.</p>
<p><i>data</i> and <i>datalen</i> indicate the address and size of the buffer of data to be signed and <i>sig</i> and <i>siglen</i> indicate the address and size of the signature buffer. The sign function draws data from the data buffer, generates a signature from it and places the output into the signature buffer. The verify function also draws data from the data buffer, then decrypts the signature and compares the result.</p>
<p>Note that the data buffer is strictly limited in capacity, typically unable to hold more bits than the size of the key. The caller is expected to have pre-digested the actual data and will thus pass the digest output to this function. The name of the digest used should be passed as part of the info string as hash=&lt;name&gt; for use in constructing the signature metadata.</p>
<p><b>keyctl_pkey_query</b>(2) can be called to find out how large the buffers need to be and what the maximum size of the data can be for a specific signature encoding.</p>
<p>Note that not all asymmetric-type keys will support these operations; further, the operations available may depend on which components of the key material are available: typically encryption only requires the public key, but decryption requires the private key as well. Which operations are supported on a particular key can also be determined using the query function.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_pkey_sign</b>() returns the amount of data written into the signature buffer. <b>keyctl_pkey_verify</b>() will return 0 in this case as it doesn't write to userspace.</p>
<p>On error the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified has been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>searchable</b> by the calling process.</dd> 
<dt><b>EINVAL</b>, <b>EBADMSG</b>, <b>EOVERFLOW</b></dt> 
<dd>Some part of the key material or signature data is bad.</dd> 
<dt><b>EKEYREJECTED</b></dt> 
<dd>Signature verification failed.</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>Some facility needed to complete the requested operation is not available. This is most probably a requested or required digest or encryption algorithm.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Bad address.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b>keyctl_pkey_query</b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
