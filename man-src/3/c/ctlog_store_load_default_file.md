---
title: "CTLOG_STORE_load_default_file(3)"
name: "ctlog_store_load_default_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctlog_store_load_default_file/"
description: "CTLOG_STORE_new_ex, CTLOG_STORE_new, CTLOG_STORE_free, CTLOG_STORE_load_default_file, CTLOG_STORE_load_file – Create and populate a Certificate Transparency log list"
---

<p>CTLOG_STORE_new_ex, CTLOG_STORE_new, CTLOG_STORE_free, CTLOG_STORE_load_default_file, CTLOG_STORE_load_file – Create and populate a Certificate Transparency log list</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 CTLOG_STORE *CTLOG_STORE_new_ex(OSSL_LIB_CTX *libctx, const char *propq);
 CTLOG_STORE *CTLOG_STORE_new(void);
 void CTLOG_STORE_free(CTLOG_STORE *store);
 int CTLOG_STORE_load_default_file(CTLOG_STORE *store);
 int CTLOG_STORE_load_file(CTLOG_STORE *store, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>A CTLOG_STORE is a container for a list of CTLOGs (Certificate Transparency logs). The list can be loaded from one or more files and then searched by LogID (see RFC 6962, Section 3.2, for the definition of a LogID).</p>
<p><b>CTLOG_STORE_new_ex()</b> creates an empty list of CT logs associated with the library context <i>libctx</i> and the property query string <i>propq</i>.</p>
<p><b>CTLOG_STORE_new()</b> does the same thing as <b>CTLOG_STORE_new_ex()</b> but with the default library context and property query string.</p>
<p>The CTLOG_STORE is then populated by <b>CTLOG_STORE_load_default_file()</b> or <b>CTLOG_STORE_load_file()</b>. <b>CTLOG_STORE_load_default_file()</b> loads from the default file, which is named <i>ct_log_list.cnf</i> in OPENSSLDIR (see the output of <b>openssl-version</b>(1)). This can be overridden using an environment variable named <b>CTLOG_FILE</b>. <b>CTLOG_STORE_load_file()</b> loads from a caller-specified file path instead. Both of these functions append any loaded CT logs to the CTLOG_STORE.</p>
<p>The expected format of the file is:</p>

<pre> enabled_logs=foo,bar
 [foo]
 description = Log 1
 key = &lt;base64-encoded DER SubjectPublicKeyInfo here&gt;
 [bar]
 description = Log 2
 key = &lt;base64-encoded DER SubjectPublicKeyInfo here&gt;
</pre>
<p>Once a CTLOG_STORE is no longer required, it should be passed to <b>CTLOG_STORE_free()</b>. This will delete all of the CTLOGs stored within, along with the CTLOG_STORE itself. If the argument is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>If there are any invalid CT logs in a file, they are skipped and the remaining valid logs will still be added to the CTLOG_STORE. A CT log will be considered invalid if it is missing a &quot;key&quot; or &quot;description&quot; field.</p> <h2>RETURN VALUES</h2>
<p>Both <b>CTLOG_STORE_load_default_file</b> and <b>CTLOG_STORE_load_file</b> return 1 if all CT logs in the file are successfully parsed and loaded, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7), <b>CTLOG_STORE_get0_log_by_id</b>(3), <b>SSL_CTX_set_ctlog_list_file</b>(3)</p> <h2>HISTORY</h2>
<p>CTLOG_STORE_new_ex was added in OpenSSL 3.0. All other functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
