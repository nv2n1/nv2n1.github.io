---
title: "OSSL_STACK_OF_X509_free(3)"
name: "ossl_stack_of_x509_free"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_stack_of_x509_free/"
description: "X509_new, X509_new_ex, X509_free, X509_up_ref, X509_chain_up_ref, OSSL_STACK_OF_X509_free – X509 certificate ASN1 allocation and deallocation functions"
---

<p>X509_new, X509_new_ex, X509_free, X509_up_ref, X509_chain_up_ref, OSSL_STACK_OF_X509_free – X509 certificate ASN1 allocation and deallocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 X509 *X509_new(void);
 X509 *X509_new_ex(OSSL_LIB_CTX *libctx, const char *propq);
 void X509_free(X509 *a);
 int X509_up_ref(X509 *a);
 STACK_OF(X509) *X509_chain_up_ref(STACK_OF(X509) *x);
 void OSSL_STACK_OF_X509_free(STACK_OF(X509) *certs);</code></pre><h2>DESCRIPTION</h2>
<p>The X509 ASN1 allocation routines allocate and free an X509 structure, which represents an X509 certificate.</p>
<p><b>X509_new_ex()</b> allocates and initializes a X509 structure with a library context of <i>libctx</i>, property query of <i>propq</i> and a reference count of <b>1</b>. Many X509 functions such as <b>X509_check_purpose()</b>, and <b>X509_verify()</b> use this library context to select which providers supply the fetched algorithms (SHA1 is used internally). This created X509 object can then be used when loading binary data using <b>d2i_X509()</b>.</p>
<p><b>X509_new()</b> is similar to <b>X509_new_ex()</b> but sets the library context and property query to NULL. This results in the default (NULL) library context being used for any X509 operations requiring algorithm fetches.</p>
<p><b>X509_free()</b> decrements the reference count of <b>X509</b> structure <b>a</b> and frees it up if the reference count is zero. If the argument is NULL, nothing is done.</p>
<p><b>X509_up_ref()</b> increments the reference count of <b>a</b>.</p>
<p><b>X509_chain_up_ref()</b> increases the reference count of all certificates in chain <b>x</b> and returns a copy of the stack, or an empty stack if <b>a</b> is NULL.</p>
<p><b>OSSL_STACK_OF_X509_free()</b> deallocates the given list of pointers to certificates after calling <b>X509_free()</b> on all its elements. If the argument is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>The function <b>X509_up_ref()</b> if useful if a certificate structure is being used by several different operations each of which will free it up after use: this avoids the need to duplicate the entire certificate structure.</p>
<p>The function <b>X509_chain_up_ref()</b> doesn't just up the reference count of each certificate. It also returns a copy of the stack, using <b>sk_X509_dup()</b>, but it serves a similar purpose: the returned chain persists after the original has been freed.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>X509_new()</b> returns NULL and sets an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise it returns a pointer to the newly allocated structure.</p>
<p><b>X509_up_ref()</b> returns 1 for success and 0 for failure.</p>
<p><b>X509_chain_up_ref()</b> returns a copy of the stack or NULL if an error occurred.</p>
<p><b>OSSL_STACK_OF_X509_free()</b> has no return value.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_new_ex()</b> was added in OpenSSL 3.0.</p>
<p><b>OSSL_STACK_OF_X509_free()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
