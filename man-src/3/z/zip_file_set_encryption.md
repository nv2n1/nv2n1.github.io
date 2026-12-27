---
title: "zip_file_set_encryption(3)"
name: "zip_file_set_encryption"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_set_encryption/"
description: "zip_file_set_encryption – set encryption method for file in zip"
---

<p><code>zip_file_set_encryption</code> – set encryption method for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_set_encryption(zip_t *archive, zip_uint64_t index, zip_uint16_t method, const char *password);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_set_encryption</code>() function sets the encryption method for the file at position <var>index</var> in the zip archive to <var>method</var> using the password <var>password</var>. The <var>method</var> is the same as returned by zip_stat(3). For the <var>method</var> argument, currently only the following values are supported:</p>
<dl> 
<dt><code>ZIP_EM_NONE</code></dt> 
<dd>No encryption.</dd> 
<dt><code>ZIP_EM_AES_128</code></dt> 
<dd>Winzip AES-128 encryption.</dd> 
<dt><code>ZIP_EM_AES_192</code></dt> 
<dd>Winzip AES-192 encryption.</dd> 
<dt><code>ZIP_EM_AES_256</code></dt> 
<dd>Winzip AES-256 encryption.</dd> 
<dt><code>ZIP_EM_TRAD_PKWARE</code></dt> 
<dd>Traditional PKWare encryption. Do not use this method, it is not secure. It is only provided for backwards compatibility.</dd>
</dl>
<p>If <var>password</var> is <code>NULL</code>, the default password provided by zip_set_default_password(3) is used.</p>
<p>The current encryption method for a file in a zip archive can be determined using zip_stat(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_set_encryption</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_ENCRNOTSUPP</code>]</dt> 
<dd>Unsupported compression method requested.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, or the argument combination is invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>Read-only zip file, no changes allowed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_encryption_method_supported(3), zip_fopen_encrypted(3), zip_fopen_index_encrypted(3), zip_set_default_password(3), zip_stat(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_set_encryption</code>() was added in libzip 1.2.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
