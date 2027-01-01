---
title: "keyctl_pkey_decrypt(3)"
name: "keyctl_pkey_decrypt"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_pkey_decrypt/"
description: "keyctl_pkey_encrypt, keyctl_pkey_decrypt – Encrypt and decrypt data"
---

<p>keyctl_pkey_encrypt, keyctl_pkey_decrypt – Encrypt and decrypt data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_pkey_encrypt(key_serial_t key, const char *info,
                         const void *data, size_t data_len,
                         void *enc, size_t enc_len);
long keyctl_pkey_decrypt(key_serial_t key, const char *info,
                         const void *enc, size_t enc_len,
                         void *data, size_t data_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_pkey_encrypt</b>() asks the kernel to use the crypto material attached to a key to encrypt a blob of data and <b>keyctl_pkey_decrypt</b>() asks the kernel to use the key to reverse the operation and recover the original data. Note that these operations may involve the kernel calling out to cryptographic hardware. The caller must have <b>search</b> permission on a key to be able to use them in this manner.</p>
<p>When invoking the function, <i>key</i> indicates the key that will provide the cryptographic material and <i>info</i> points to a space- or tab-separated string of &quot;key[=value]&quot; parameters that indicate things like encoding forms and passwords to unlock the key; see <a href="/docs/linux/man/7-asymmetric-key/">asymmetric-key</a>(7) for more information.</p>
<p><i>data</i> and <i>datalen</i> indicate the address and size of the decrypted data buffer and <i>enc</i> and <i>enclen</i> indicate the address and size of the encrypted data buffer. The encrypt function draws data from the decrypted data buffer and places the output into the encryption buffer. The decrypt function does the reverse, drawing from the encryption buffer and writing into the data buffer.</p>
<p><b>keyctl_pkey_query</b>(2) can be called to find out how large the buffers need to be.</p>
<p>Note that not all asymmetric-type keys will support these operations; further, the operations available may depend on which components of the key material are available: typically encryption only requires the public key, but decryption requires the private key as well. Which operations are supported on a particular key can also be determined using the query function.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_pkey_encrypt</b>() and <b>keyctl_pkey_decrypt</b>() return the amount of data written into the output buffer. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified has been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>searchable</b> by the calling process.</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>Some facility needed to complete the requested operation is not available. This is most probably a requested or required digest or encryption algorithm.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Bad address.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b>keyctl_pkey_query</b>(3), <b>keyctl_pkey_sign</b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
