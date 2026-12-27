---
title: "SCT_get_validation_status(3)"
name: "sct_get_validation_status"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sct_get_validation_status/"
description: "SCT_validate, SCT_LIST_validate, SCT_get_validation_status – checks Signed Certificate Timestamps (SCTs) are valid"
---

<p>SCT_validate, SCT_LIST_validate, SCT_get_validation_status – checks Signed Certificate Timestamps (SCTs) are valid</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 typedef enum {
     SCT_VALIDATION_STATUS_NOT_SET,
     SCT_VALIDATION_STATUS_UNKNOWN_LOG,
     SCT_VALIDATION_STATUS_VALID,
     SCT_VALIDATION_STATUS_INVALID,
     SCT_VALIDATION_STATUS_UNVERIFIED,
     SCT_VALIDATION_STATUS_UNKNOWN_VERSION
 } sct_validation_status_t;
 int SCT_validate(SCT *sct, const CT_POLICY_EVAL_CTX *ctx);
 int SCT_LIST_validate(const STACK_OF(SCT) *scts, CT_POLICY_EVAL_CTX *ctx);
 sct_validation_status_t SCT_get_validation_status(const SCT *sct);</code></pre><h2>DESCRIPTION</h2>
<p><b>SCT_validate()</b> will check that an SCT is valid and verify its signature. <b>SCT_LIST_validate()</b> performs the same checks on an entire stack of SCTs. The result of the validation checks can be obtained by passing the SCT to <b>SCT_get_validation_status()</b>.</p>
<p>A CT_POLICY_EVAL_CTX must be provided that specifies:</p>
<ul> <li>The certificate the SCT was issued for. <p>Failure to provide the certificate will result in the validation status being SCT_VALIDATION_STATUS_UNVERIFIED.</p> </li> <li>The issuer of that certificate. <p>This is only required if the SCT was issued for a pre-certificate (see RFC 6962). If it is required but not provided, the validation status will be SCT_VALIDATION_STATUS_UNVERIFIED.</p> </li> <li>A CTLOG_STORE that contains the CT log that issued this SCT. <p>If the SCT was issued by a log that is not in this CTLOG_STORE, the validation status will be SCT_VALIDATION_STATUS_UNKNOWN_LOG.</p> </li>
</ul>
<p>If the SCT is of an unsupported version (only v1 is currently supported), the validation status will be SCT_VALIDATION_STATUS_UNKNOWN_VERSION.</p>
<p>If the SCT's signature is incorrect, its timestamp is in the future (relative to the time in CT_POLICY_EVAL_CTX), or if it is otherwise invalid, the validation status will be SCT_VALIDATION_STATUS_INVALID.</p>
<p>If all checks pass, the validation status will be SCT_VALIDATION_STATUS_VALID.</p> <h2>NOTES</h2>
<p>A return value of 0 from <b>SCT_LIST_validate()</b> should not be interpreted as a failure. At a minimum, only one valid SCT may provide sufficient confidence that a certificate has been publicly logged.</p> <h2>RETURN VALUES</h2>
<p><b>SCT_validate()</b> returns a negative integer if an internal error occurs, 0 if the SCT fails validation, or 1 if the SCT passes validation.</p>
<p><b>SCT_LIST_validate()</b> returns a negative integer if an internal error occurs, 0 if any of SCTs fails validation, or 1 if they all pass validation.</p>
<p><b>SCT_get_validation_status()</b> returns the validation status of the SCT. If <b>SCT_validate()</b> or <b>SCT_LIST_validate()</b> have not been passed that SCT, the returned value will be SCT_VALIDATION_STATUS_NOT_SET.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
