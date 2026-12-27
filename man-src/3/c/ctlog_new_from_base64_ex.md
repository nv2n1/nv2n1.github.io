---
title: "CTLOG_new_from_base64_ex(3)"
name: "ctlog_new_from_base64_ex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctlog_new_from_base64_ex/"
description: "CTLOG_new_ex, CTLOG_new, CTLOG_new_from_base64, CTLOG_new_from_base64_ex, CTLOG_free, CTLOG_get0_name, CTLOG_get0_log_id, CTLOG_get0_public_key – encapsulates information about a Certificate Transparency log"
---

<p>CTLOG_new_ex, CTLOG_new, CTLOG_new_from_base64, CTLOG_new_from_base64_ex, CTLOG_free, CTLOG_get0_name, CTLOG_get0_log_id, CTLOG_get0_public_key – encapsulates information about a Certificate Transparency log</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 CTLOG *CTLOG_new_ex(EVP_PKEY *public_key, const char *name,
                     OSSL_LIB_CTX *libctx, const char *propq);
 CTLOG *CTLOG_new(EVP_PKEY *public_key, const char *name);
 int CTLOG_new_from_base64_ex(CTLOG **ct_log, const char *pkey_base64,
                              const char *name, OSSL_LIB_CTX *libctx,
                              const char *propq);
 int CTLOG_new_from_base64(CTLOG ** ct_log,
                           const char *pkey_base64, const char *name);
 void CTLOG_free(CTLOG *log);
 const char *CTLOG_get0_name(const CTLOG *log);
 void CTLOG_get0_log_id(const CTLOG *log, const uint8_t **log_id,
                        size_t *log_id_len);
 EVP_PKEY *CTLOG_get0_public_key(const CTLOG *log);</code></pre><h2>DESCRIPTION</h2>
<p><b>CTLOG_new_ex()</b> returns a new CTLOG that represents the Certificate Transparency (CT) log with the given public key and associates it with the library context <i>libctx</i> and property query string <i>propq</i>. A name must also be provided that can be used to help users identify this log. Ownership of the public key is transferred.</p>
<p><b>CTLOG_new()</b> does the same thing as <b>CTLOG_new_ex()</b> but with the default library context and the default property query string.</p>
<p><b>CTLOG_new_from_base64_ex()</b> also creates a new CTLOG, but takes the public key in base64-encoded DER form and sets the ct_log pointer to point to the new CTLOG. The base64 will be decoded and the public key parsed. The CTLOG will be associated with the given library context <i>libctx</i> and property query string <i>propq</i>.</p>
<p><b>CTLOG_new_from_base64()</b> does the same thing as <b>CTLOG_new_from_base64_ex()</b> except that the default library context and property query string are used.</p>
<p>Regardless of whether <b>CTLOG_new()</b> or <b>CTLOG_new_from_base64()</b> is used, it is the caller's responsibility to pass the CTLOG to <b>CTLOG_free()</b> once it is no longer needed. This will delete it and, if created by <b>CTLOG_new()</b>, the EVP_PKEY that was passed to it. If the argument to <b>CTLOG_free()</b> is NULL, nothing is done.</p>
<p><b>CTLOG_get0_name()</b> returns the name of the log, as provided when the CTLOG was created. Ownership of the string remains with the CTLOG.</p>
<p><b>CTLOG_get0_log_id()</b> sets *log_id to point to a string containing that log's LogID (see RFC 6962). It sets *log_id_len to the length of that LogID. For a v1 CT log, the LogID will be a SHA-256 hash (i.e. 32 bytes long). Ownership of the string remains with the CTLOG.</p>
<p><b>CTLOG_get0_public_key()</b> returns the public key of the CT log. Ownership of the EVP_PKEY remains with the CTLOG.</p> <h2>RETURN VALUES</h2>
<p><b>CTLOG_new()</b> will return NULL if an error occurs.</p>
<p><b>CTLOG_new_from_base64()</b> will return 1 on success, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>CTLOG_new_ex()</b> and <b>CTLOG_new_from_base64_ex()</b> were added in OpenSSL 3.0. All other functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
