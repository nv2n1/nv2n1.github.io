---
title: "keyctl_pkey_query(3)"
name: "keyctl_pkey_query"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_pkey_query/"
description: "keyctl_pkey_query – Query public key parameters"
---

<p>keyctl_pkey_query – Query public key parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_pkey_query(key_serial_t key, const char *info,
                       struct keyctl_pkey_query *result);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_pkey_query</b>() queries the public key parameters associated with a kernel key that supports these operations (typically <b>asymmetric</b>-type). The caller must have <b>search</b> permission on the target key to be able to query its parameters.</p>
<p>When invoking the function, <i>key</i> indicates the key to be queried, <i>info</i> points to a space- or tab-separated string of &quot;key[=value]&quot; parameters and <i>result</i> points to a buffer in which the result will be placed.</p>
<p>The parameters that can be used in the <i>info</i> parameter string are dependent on the type of key. Parameters can specify such things as encoding types (such as &quot;enc=pkcs1&quot;); see <a href="/docs/linux/man/7-asymmetric-key/">asymmetric-key</a>(7) for more information.</p>
<p>If successful, the result is written into the following struct:</p>

<pre>struct keyctl_pkey_query {
        unsigned int    supported_ops;
        unsigned int    key_size;
        unsigned short  max_data_size;
        unsigned short  max_sig_size;
        unsigned short  max_enc_size;
        unsigned short  max_dec_size;
};
</pre><p>The <i>supported_ops</i> field contains a bitmask of the following constants:</p>

<table> <tr> <td><b>KEYCTL_SUPPORTS_ENCRYPT</b></td> </tr> <tr> <td><b>KEYCTL_SUPPORTS_DECRYPT</b></td> </tr> <tr> <td><b>KEYCTL_SUPPORTS_SIGN</b></td> </tr> <tr> <td><b>KEYCTL_SUPPORTS_VERIFY</b></td> </tr>
</table><p>indicating what operations are supported and thus which of the other <b>keyctl_pkey_*</b>() operations can be used with this key.</p>
<p>The <i>key_size</i> field indicates the number of bits in the key size and the <i>max_data_size</i>, <i>max_sig_size</i>, <i>max_enc_size</i> and <i>max_dec_size</i> fields indicate the maximum sizes in bytes of a blob of data to be signed, a signature blob, a blob to be encrypted and a blob to be decrypted respectively.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_pkey_query</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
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
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b>keyctl_pkey_encrypt</b>(3), <b>keyctl_pkey_sign</b>(3), <b><a href="/docs/linux/man/7-asymmetric-key/">asymmetric-key</a></b>(7), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
