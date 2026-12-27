---
title: "CTLOG_STORE_get0_log_by_id(3)"
name: "ctlog_store_get0_log_by_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctlog_store_get0_log_by_id/"
description: "CTLOG_STORE_get0_log_by_id – Get a Certificate Transparency log from a CTLOG_STORE"
---

<p>CTLOG_STORE_get0_log_by_id – Get a Certificate Transparency log from a CTLOG_STORE</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 const CTLOG *CTLOG_STORE_get0_log_by_id(const CTLOG_STORE *store,
                                         const uint8_t *log_id,
                                         size_t log_id_len);</code></pre><h2>DESCRIPTION</h2>
<p>A Signed Certificate Timestamp (SCT) identifies the Certificate Transparency (CT) log that issued it using the log's LogID (see RFC 6962, Section 3.2). Therefore, it is useful to be able to look up more information about a log (e.g. its public key) using this LogID.</p>
<p><b>CTLOG_STORE_get0_log_by_id()</b> provides a way to do this. It will find a CTLOG in a CTLOG_STORE that has a given LogID.</p> <h2>RETURN VALUES</h2>
<p><b>CTLOG_STORE_get0_log_by_id</b> returns a CTLOG with the given LogID, if it exists in the given CTLOG_STORE, otherwise it returns NULL.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7), <b>CTLOG_STORE_new</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>CTLOG_STORE_get0_log_by_id()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
