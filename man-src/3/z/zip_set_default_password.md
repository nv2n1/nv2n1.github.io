---
title: "zip_set_default_password(3)"
name: "zip_set_default_password"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_set_default_password/"
description: "zip_set_default_password – set default password for encrypted files in zip"
---

<p><code>zip_set_default_password</code> – set default password for encrypted files in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_set_default_password(zip_t *archive, const char *password);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_set_default_password</code>() function sets the default password used when accessing encrypted files. If <var>password</var> is <code>NULL</code> or the empty string, the default password is unset.</p>
<p>If you prefer a different password for single files, use zip_fopen_encrypted(3) instead of zip_fopen(3). Usually, however, the same password is used for every file in an zip archive.</p>
<p>The password is not verified when calling this function. See the CAVEATS section in zip_fopen_encrypted(3) for more details about password handling.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_set_default_password</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fopen(3), zip_fopen_encrypted(3)</p> <h2>HISTORY</h2>
<p><code>zip_set_default_password</code>() was added in libzip 0.10.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
