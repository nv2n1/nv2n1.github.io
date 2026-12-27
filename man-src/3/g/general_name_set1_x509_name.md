---
title: "GENERAL_NAME_set1_X509_NAME(3)"
name: "general_name_set1_x509_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-general_name_set1_x509_name/"
description: "GENERAL_NAME, GENERAL_NAME_set1_X509_NAME – GENERAL_NAME method routines"
---

<p>GENERAL_NAME, GENERAL_NAME_set1_X509_NAME – GENERAL_NAME method routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 typedef struct GENERAL_NAME_st GENERAL_NAME;
 int GENERAL_NAME_set1_X509_NAME(GENERAL_NAME **tgt, const X509_NAME *src);</code></pre><h2>DESCRIPTION</h2>
<p><b>GENERAL_NAME_set1_X509_NAME()</b> creates a new GENERAL_NAME of type GEN_DIRNAME and populates it based on provided X509_NAME <i>src</i> which can be NULL. <i>tgt</i> must not be NULL. If successful, <i>*tgt</i> will be set to point to the newly created GENERAL_NAME.</p> <h2>RETURN VALUES</h2>
<p><b>GENERAL_NAME_set1_X509_NAME()</b> return 1 on success, 0 on error.</p> <h2>HISTORY</h2>
<p><b>GENERAL_NAME_set1_X509_NAME()</b> was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
