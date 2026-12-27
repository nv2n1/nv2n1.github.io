---
title: "SCT_set_log_entry_type(3)"
name: "sct_set_log_entry_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sct_set_log_entry_type/"
description: "SCT_new, SCT_new_from_base64, SCT_free, SCT_LIST_free, SCT_get_version, SCT_set_version, SCT_get_log_entry_type, SCT_set_log_entry_type, SCT_get0_log_id, SCT_set0_log_id, SCT_set1_log_id, SCT_get_timestamp, SCT_set_timestamp, SCT_get_signature_nid, SCT_set_signature_nid, SCT_get0_signature, SCT_set0_signature, SCT_set1_signature, SCT_get0_extensions, SCT_set0_extensions, SCT_set1_extensions, SCT_get_source, SCT_set_source – A Certificate Transparency Signed Certificate Timestamp"
---

<p>SCT_new, SCT_new_from_base64, SCT_free, SCT_LIST_free, SCT_get_version, SCT_set_version, SCT_get_log_entry_type, SCT_set_log_entry_type, SCT_get0_log_id, SCT_set0_log_id, SCT_set1_log_id, SCT_get_timestamp, SCT_set_timestamp, SCT_get_signature_nid, SCT_set_signature_nid, SCT_get0_signature, SCT_set0_signature, SCT_set1_signature, SCT_get0_extensions, SCT_set0_extensions, SCT_set1_extensions, SCT_get_source, SCT_set_source - A Certificate Transparency Signed Certificate Timestamp</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 typedef enum {
     CT_LOG_ENTRY_TYPE_NOT_SET = -1,
     CT_LOG_ENTRY_TYPE_X509 = 0,
     CT_LOG_ENTRY_TYPE_PRECERT = 1
 } ct_log_entry_type_t;
 typedef enum {
     SCT_VERSION_NOT_SET = -1,
     SCT_VERSION_V1 = 0
 } sct_version_t;
 typedef enum {
     SCT_SOURCE_UNKNOWN,
     SCT_SOURCE_TLS_EXTENSION,
     SCT_SOURCE_X509V3_EXTENSION,
     SCT_SOURCE_OCSP_STAPLED_RESPONSE
 } sct_source_t;
 SCT *SCT_new(void);
 SCT *SCT_new_from_base64(unsigned char version,
                          const char *logid_base64,
                          ct_log_entry_type_t entry_type,
                          uint64_t timestamp,
                          const char *extensions_base64,
                          const char *signature_base64);
 void SCT_free(SCT *sct);
 void SCT_LIST_free(STACK_OF(SCT) *a);
 sct_version_t SCT_get_version(const SCT *sct);
 int SCT_set_version(SCT *sct, sct_version_t version);
 ct_log_entry_type_t SCT_get_log_entry_type(const SCT *sct);
 int SCT_set_log_entry_type(SCT *sct, ct_log_entry_type_t entry_type);
 size_t SCT_get0_log_id(const SCT *sct, unsigned char **log_id);
 int SCT_set0_log_id(SCT *sct, unsigned char *log_id, size_t log_id_len);
 int SCT_set1_log_id(SCT *sct, const unsigned char *log_id, size_t log_id_len);
 uint64_t SCT_get_timestamp(const SCT *sct);
 void SCT_set_timestamp(SCT *sct, uint64_t timestamp);
 int SCT_get_signature_nid(const SCT *sct);
 int SCT_set_signature_nid(SCT *sct, int nid);
 size_t SCT_get0_signature(const SCT *sct, unsigned char **sig);
 void SCT_set0_signature(SCT *sct, unsigned char *sig, size_t sig_len);
 int SCT_set1_signature(SCT *sct, const unsigned char *sig, size_t sig_len);
 size_t SCT_get0_extensions(const SCT *sct, unsigned char **ext);
 void SCT_set0_extensions(SCT *sct, unsigned char *ext, size_t ext_len);
 int SCT_set1_extensions(SCT *sct, const unsigned char *ext, size_t ext_len);
 sct_source_t SCT_get_source(const SCT *sct);
 int SCT_set_source(SCT *sct, sct_source_t source);</code></pre><h2>DESCRIPTION</h2>
<p>Signed Certificate Timestamps (SCTs) are defined by RFC 6962, Section 3.2. They constitute a promise by a Certificate Transparency (CT) log to publicly record a certificate. By cryptographically verifying that a log did indeed issue an SCT, some confidence can be gained that the certificate is publicly known.</p>
<p>An internal representation of an SCT can be created in one of two ways. The first option is to create a blank SCT, using <b>SCT_new()</b>, and then populate it using:</p>
<ul> <li><b>SCT_set_version()</b> to set the SCT version. <p>Only SCT_VERSION_V1 is currently supported.</p> </li> <li><b>SCT_set_log_entry_type()</b> to set the type of certificate the SCT was issued for: <p><b>CT_LOG_ENTRY_TYPE_X509</b> for a normal certificate. <b>CT_LOG_ENTRY_TYPE_PRECERT</b> for a pre-certificate.</p> </li> <li><b>SCT_set0_log_id()</b> or <b>SCT_set1_log_id()</b> to set the LogID of the CT log that the SCT came from. <p>The former takes ownership, whereas the latter makes a copy. See RFC 6962, Section 3.2 for the definition of LogID.</p> </li> <li><b>SCT_set_timestamp()</b> to set the time the SCT was issued (time in milliseconds since the Unix Epoch).</li> <li><b>SCT_set_signature_nid()</b> to set the NID of the signature.</li> <li><b>SCT_set0_signature()</b> or <b>SCT_set1_signature()</b> to set the raw signature value. <p>The former takes ownership, whereas the latter makes a copy.</p> </li> <li><b>SCT_set0_extensions()</b> or <b>SCT_set1_extensions</b> to provide SCT extensions. <p>The former takes ownership, whereas the latter makes a copy.</p> </li>
</ul>
<p>Alternatively, the SCT can be pre-populated from the following data using <b>SCT_new_from_base64()</b>:</p>
<ul> <li>The SCT version (only SCT_VERSION_V1 is currently supported).</li> <li>The LogID (see RFC 6962, Section 3.2), base64 encoded.</li> <li>The type of certificate the SCT was issued for: <b>CT_LOG_ENTRY_TYPE_X509</b> for a normal certificate. <b>CT_LOG_ENTRY_TYPE_PRECERT</b> for a pre-certificate.</li> <li>The time that the SCT was issued (time in milliseconds since the Unix Epoch).</li> <li>The SCT extensions, base64 encoded.</li> <li>The SCT signature, base64 encoded.</li>
</ul>
<p><b>SCT_set_source()</b> can be used to record where the SCT was found (TLS extension, X.509 certificate extension or OCSP response). This is not required for verifying the SCT.</p>
<p><b>SCT_free()</b> frees the specified SCT. If the argument is NULL, nothing is done.</p>
<p><b>SCT_LIST_free()</b> frees the specified stack of SCTs. If the argument is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>Some of the setters return int, instead of void. These will all return 1 on success, 0 on failure. They will not make changes on failure.</p>
<p>All of the setters will reset the validation status of the SCT to SCT_VALIDATION_STATUS_NOT_SET (see <b>SCT_validate</b>(3)).</p>
<p><b>SCT_set_source()</b> will call <b>SCT_set_log_entry_type()</b> if the type of certificate the SCT was issued for can be inferred from where the SCT was found. For example, an SCT found in an X.509 extension must have been issued for a pre- certificate.</p>
<p><b>SCT_set_source()</b> will not refuse unknown values.</p> <h2>RETURN VALUES</h2>
<p><b>SCT_set_version()</b> returns 1 if the specified version is supported, 0 otherwise.</p>
<p><b>SCT_set_log_entry_type()</b> returns 1 if the specified log entry type is supported, 0 otherwise.</p>
<p><b>SCT_set0_log_id()</b> and <b>SCT_set1_log_id</b> return 1 if the specified LogID is a valid SHA-256 hash, 0 otherwise. Additionally, <b>SCT_set1_log_id</b> returns 0 if malloc fails.</p>
<p><b>SCT_set_signature_nid</b> returns 1 if the specified NID is supported, 0 otherwise.</p>
<p><b>SCT_set1_extensions</b> and <b>SCT_set1_signature</b> return 1 if the supplied buffer is copied successfully, 0 otherwise (i.e. if malloc fails).</p>
<p><b>SCT_set_source</b> returns 1 on success, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7), <b>SCT_validate</b>(3), <b>OBJ_nid2obj</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
