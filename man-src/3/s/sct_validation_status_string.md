---
title: "SCT_validation_status_string(3)"
name: "sct_validation_status_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sct_validation_status_string/"
description: "SCT_print, SCT_LIST_print, SCT_validation_status_string – Prints Signed Certificate Timestamps in a human-readable way"
---

<p>SCT_print, SCT_LIST_print, SCT_validation_status_string – Prints Signed Certificate Timestamps in a human-readable way</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 void SCT_print(const SCT *sct, BIO *out, int indent, const CTLOG_STORE *logs);
 void SCT_LIST_print(const STACK_OF(SCT) *sct_list, BIO *out, int indent,
                     const char *separator, const CTLOG_STORE *logs);
 const char *SCT_validation_status_string(const SCT *sct);</code></pre><h2>DESCRIPTION</h2>
<p><b>SCT_print()</b> prints a single Signed Certificate Timestamp (SCT) to a <b>BIO</b> in a human-readable format. <b>SCT_LIST_print()</b> prints an entire list of SCTs in a similar way. A separator can be specified to delimit each SCT in the output.</p>
<p>The output can be indented by a specified number of spaces. If a <b>CTLOG_STORE</b> is provided, it will be used to print the description of the CT log that issued each SCT (if that log is in the CTLOG_STORE). Alternatively, NULL can be passed as the CTLOG_STORE parameter to disable this feature.</p>
<p><b>SCT_validation_status_string()</b> will return the validation status of an SCT as a human-readable string. Call <b>SCT_validate()</b> or <b>SCT_LIST_validate()</b> beforehand in order to set the validation status of an SCT first.</p> <h2>RETURN VALUES</h2>
<p><b>SCT_validation_status_string()</b> returns a NUL-terminated string representing the validation status of an <b>SCT</b> object.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7), <b>bio</b>(7), <b>CTLOG_STORE_new</b>(3), <b>SCT_validate</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
