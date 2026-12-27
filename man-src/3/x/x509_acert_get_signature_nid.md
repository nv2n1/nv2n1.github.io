---
title: "X509_ACERT_get_signature_nid(3)"
name: "x509_acert_get_signature_nid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_get_signature_nid/"
description: "X509_get0_signature, X509_REQ_set0_signature, X509_REQ_set1_signature_algo, X509_get_signature_nid, X509_get0_tbs_sigalg, X509_REQ_get0_signature, X509_REQ_get_signature_nid, X509_CRL_get0_signature, X509_CRL_get_signature_nid, X509_CRL_get0_tbs_sigalg, X509_get_signature_info, X509_SIG_INFO_get, X509_SIG_INFO_set, X509_ACERT_get0_signature, X509_ACERT_get0_info_sigalg, X509_ACERT_get_signature_nid – signature information"
---

<p>X509_get0_signature, X509_REQ_set0_signature, X509_REQ_set1_signature_algo, X509_get_signature_nid, X509_get0_tbs_sigalg, X509_REQ_get0_signature, X509_REQ_get_signature_nid, X509_CRL_get0_signature, X509_CRL_get_signature_nid, X509_CRL_get0_tbs_sigalg, X509_get_signature_info, X509_SIG_INFO_get, X509_SIG_INFO_set, X509_ACERT_get0_signature, X509_ACERT_get0_info_sigalg, X509_ACERT_get_signature_nid - signature information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 void X509_get0_signature(const ASN1_BIT_STRING **psig,
                          const X509_ALGOR **palg,
                          const X509 *x);
 void X509_REQ_set0_signature(X509_REQ *req, ASN1_BIT_STRING *psig);
 int X509_REQ_set1_signature_algo(X509_REQ *req, X509_ALGOR *palg);
 int X509_get_signature_nid(const X509 *x);
 const X509_ALGOR *X509_get0_tbs_sigalg(const X509 *x);
 void X509_REQ_get0_signature(const X509_REQ *crl,
                              const ASN1_BIT_STRING **psig,
                              const X509_ALGOR **palg);
 int X509_REQ_get_signature_nid(const X509_REQ *crl);
 const X509_ALGOR *X509_ACERT_get0_info_sigalg(const X509_ACERT *x);
 void X509_CRL_get0_signature(const X509_CRL *crl,
                              const ASN1_BIT_STRING **psig,
                              const X509_ALGOR **palg);
 int X509_CRL_get_signature_nid(const X509_CRL *crl);
 const X509_ALGOR *X509_CRL_get0_tbs_sigalg(const X509_crl *crl);
 int X509_get_signature_info(const X509 *x, int *mdnid, int *pknid, int *secbits,
                             uint32_t *flags);
 int X509_SIG_INFO_get(const X509_SIG_INFO *siginf, int *mdnid, int *pknid,
                      int *secbits, uint32_t *flags);
 void X509_SIG_INFO_set(X509_SIG_INFO *siginf, int mdnid, int pknid,
                        int secbits, uint32_t flags);
 #include &lt;openssl/x509_acert.h&gt;
 void X509_ACERT_get0_signature(const X509_ACERT *x,
                                const ASN1_BIT_STRING **psig,
                                const X509_ALGOR **palg);
 int X509_ACERT_get_signature_nid(const X509_ACERT *x);</code></pre><h2>DESCRIPTION</h2>
<p>X509_get0_signature() sets *psig to the signature of x and *palg to the signature algorithm of x. The values returned are internal pointers which MUST NOT be freed up after the call.</p><p>X509_set0_signature() and X509_REQ_set1_signature_algo() are the equivalent setters for the two values of X509_get0_signature().</p><p>X509_get0_tbs_sigalg() and X509_CRL_get0_tbs_sigalg() return the signature algorithm in the signed portion of the certificate or CRL.</p><p>X509_get_signature_nid() returns the NID corresponding to the signature algorithm of x.</p><p>X509_REQ_get0_signature(), X509_REQ_get_signature_nid() X509_CRL_get0_signature() and X509_CRL_get_signature_nid() perform the same function for certificate requests and CRLs.</p><p>X509_get_signature_info() retrieves information about the signature of certificate x. The NID of the signing digest is written to *mdnid, the public key algorithm to *pknid, the effective security bits to *secbits and flag details to *flags. Any of the parameters can be set to NULL if the information is not required.</p><p>X509_SIG_INFO_get() and X509_SIG_INFO_set() get and set information about a signature in an X509_SIG_INFO structure. They are only used by implementations of algorithms which need to set custom signature information: most applications will never need to call them.</p><p>X509_ACERT_get0_signature(), X509_ACERT_get_signature_nid() and X509_ACERT_get0_info_sigalg() perform the same function for attribute certificates.</p><h2>NOTES</h2>
<p>These functions provide lower level access to signatures in certificates where an application wishes to analyse or generate a signature in a form where <b>X509_sign()</b> et al is not appropriate (for example a non standard or unsupported format).</p>
<p>The security bits returned by <b>X509_get_signature_info()</b> refers to information available from the certificate signature (such as the signing digest). In some cases the actual security of the signature is less because the signing key is less secure: for example a certificate signed using SHA-512 and a 1024 bit RSA key.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_signature_nid()</b>, <b>X509_REQ_get_signature_nid()</b> and <b>X509_CRL_get_signature_nid()</b> return a NID.</p>
<p><b>X509_get0_signature()</b>, <b>X509_REQ_get0_signature()</b> and <b>X509_CRL_get0_signature()</b> do not return values.</p>
<p><b>X509_get_signature_info()</b> returns 1 if the signature information returned is valid or 0 if the information is not available (e.g. unknown algorithms or malformed parameters).</p>
<p><b>X509_REQ_set1_signature_algo()</b> returns 0 on success; or 1 on an error (e.g. null ALGO pointer). X509_REQ_set0_signature does not return an error value.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_get0_signature()</b> and <b>X509_get_signature_nid()</b> functions were added in OpenSSL 1.0.2.</p>
<p>The <b>X509_REQ_get0_signature()</b>, <b>X509_REQ_get_signature_nid()</b>, <b>X509_CRL_get0_signature()</b> and <b>X509_CRL_get_signature_nid()</b> were added in OpenSSL 1.1.0.</p>
<p>The <b>X509_REQ_set0_signature()</b> and <b>X509_REQ_set1_signature_algo()</b> were added in OpenSSL 1.1.1e.</p>
<p>The <b>X509_ACERT_get0_signature()</b>, <b>X509_ACERT_get0_info_sigalg()</b> and <b>X509_ACERT_get_signature_nid()</b> functions were added in OpenSSL 3.4.</p>
<p>The <b>X509_CRL_get0_tbs_sigalg()</b> function was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
