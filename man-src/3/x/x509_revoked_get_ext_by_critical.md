---
title: "X509_REVOKED_get_ext_by_critical(3)"
name: "x509_revoked_get_ext_by_critical"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_revoked_get_ext_by_critical/"
description: "X509v3_get_ext_count, X509v3_get_ext, X509v3_get_ext_by_NID, X509v3_get_ext_by_OBJ, X509v3_get_ext_by_critical, X509v3_delete_ext, X509v3_delete_extension, X509v3_add_ext, X509v3_add_extensions, X509_get_ext_count, X509_get_ext, X509_get_ext_by_NID, X509_get_ext_by_OBJ, X509_get_ext_by_critical, X509_delete_ext, X509_add_ext, X509_CRL_get_ext_count, X509_CRL_get_ext, X509_CRL_get_ext_by_NID, X509_CRL_get_ext_by_OBJ, X509_CRL_get_ext_by_critical, X509_CRL_delete_ext, X509_CRL_add_ext, X509_REVOKED_get_ext_count, X509_REVOKED_get_ext, X509_REVOKED_get_ext_by_NID, X509_REVOKED_get_ext_by_OBJ, X509_REVOKED_get_ext_by_critical, X509_REVOKED_delete_ext, X509_REVOKED_add_ext – extension stack utility functions"
---

<p>X509v3_get_ext_count, X509v3_get_ext, X509v3_get_ext_by_NID, X509v3_get_ext_by_OBJ, X509v3_get_ext_by_critical, X509v3_delete_ext, X509v3_delete_extension, X509v3_add_ext, X509v3_add_extensions, X509_get_ext_count, X509_get_ext, X509_get_ext_by_NID, X509_get_ext_by_OBJ, X509_get_ext_by_critical, X509_delete_ext, X509_add_ext, X509_CRL_get_ext_count, X509_CRL_get_ext, X509_CRL_get_ext_by_NID, X509_CRL_get_ext_by_OBJ, X509_CRL_get_ext_by_critical, X509_CRL_delete_ext, X509_CRL_add_ext, X509_REVOKED_get_ext_count, X509_REVOKED_get_ext, X509_REVOKED_get_ext_by_NID, X509_REVOKED_get_ext_by_OBJ, X509_REVOKED_get_ext_by_critical, X509_REVOKED_delete_ext, X509_REVOKED_add_ext - extension stack utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509v3_get_ext_count(const STACK_OF(X509_EXTENSION) *x);
 const X509_EXTENSION *X509v3_get_ext(const STACK_OF(X509_EXTENSION) *x, int loc);
 int X509v3_get_ext_by_NID(const STACK_OF(X509_EXTENSION) *x,
                           int nid, int lastpos);
 int X509v3_get_ext_by_OBJ(const STACK_OF(X509_EXTENSION) *x,
                           const ASN1_OBJECT *obj, int lastpos);
 int X509v3_get_ext_by_critical(const STACK_OF(X509_EXTENSION) *x,
                                int crit, int lastpos);
 X509_EXTENSION *X509v3_delete_ext(STACK_OF(X509_EXTENSION) *x, int loc);
 X509_EXTENSION *X509v3_delete_extension(STACK_OF(X509_EXTENSION) **x, int loc);
 STACK_OF(X509_EXTENSION) *X509v3_add_ext(STACK_OF(X509_EXTENSION) **x,
                                          const X509_EXTENSION *ex, int loc);
 STACK_OF(X509_EXTENSION)
      *X509v3_add_extensions(STACK_OF(X509_EXTENSION) **target,
                             const STACK_OF(X509_EXTENSION) *exts);
 int X509_get_ext_count(const X509 *x);
 const X509_EXTENSION *X509_get_ext(const X509 *x, int loc);
 int X509_get_ext_by_NID(const X509 *x, int nid, int lastpos);
 int X509_get_ext_by_OBJ(const X509 *x, const ASN1_OBJECT *obj, int lastpos);
 int X509_get_ext_by_critical(const X509 *x, int crit, int lastpos);
 X509_EXTENSION *X509_delete_ext(X509 *x, int loc);
 int X509_add_ext(X509 *x, const X509_EXTENSION *ex, int loc);
 int X509_CRL_get_ext_count(const X509_CRL *x);
 const X509_EXTENSION *X509_CRL_get_ext(const X509_CRL *x, int loc);
 int X509_CRL_get_ext_by_NID(const X509_CRL *x, int nid, int lastpos);
 int X509_CRL_get_ext_by_OBJ(const X509_CRL *x, const ASN1_OBJECT *obj,
                             int lastpos);
 int X509_CRL_get_ext_by_critical(const X509_CRL *x, int crit, int lastpos);
 X509_EXTENSION *X509_CRL_delete_ext(X509_CRL *x, int loc);
 int X509_CRL_add_ext(X509_CRL *x, const X509_EXTENSION *ex, int loc);
 int X509_REVOKED_get_ext_count(const X509_REVOKED *x);
 const X509_EXTENSION *X509_REVOKED_get_ext(const X509_REVOKED *x, int loc);
 int X509_REVOKED_get_ext_by_NID(const X509_REVOKED *x, int nid, int lastpos);
 int X509_REVOKED_get_ext_by_OBJ(const X509_REVOKED *x, const ASN1_OBJECT *obj,
                                 int lastpos);
 int X509_REVOKED_get_ext_by_critical(const X509_REVOKED *x, int crit, int lastpos);
 X509_EXTENSION *X509_REVOKED_delete_ext(X509_REVOKED *x, int loc);
 int X509_REVOKED_add_ext(X509_REVOKED *x, X509_EXTENSION *ex, int loc);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509v3_get_ext_count()</b> retrieves the number of extensions in <i>x</i>.</p>
<p><b>X509v3_get_ext()</b> retrieves extension <i>loc</i> from <i>x</i>. The index <i>loc</i> can take any value from 0 to X509_get_ext_count(<i>x</i>) - 1. The returned extension is an internal pointer which <b>MUST NOT</b> be freed by the application.</p>
<p><b>X509v3_get_ext_by_NID()</b> and <b>X509v3_get_ext_by_OBJ()</b> look for an extension with <i>nid</i> or <i>obj</i> from extension STACK <i>x</i>. The search starts from the extension after <i>lastpos</i> or from the beginning if <i>lastpos</i> is -1. If the extension is found, its index is returned, otherwise -1 is returned.</p>
<p><b>X509v3_get_ext_by_critical()</b> is similar to <b>X509v3_get_ext_by_NID()</b> except it looks for an extension of criticality <i>crit</i>. A zero value for <i>crit</i> looks for a non-critical extension. A nonzero value looks for a critical extension.</p>
<p><b>X509v3_delete_ext()</b> deletes the extension with index <i>loc</i> from <i>x</i>. The deleted extension is returned and must be freed by the caller. If <i>loc</i> is an invalid index value, NULL is returned.</p>
<p><b>X509v3_delete_extension()</b> extends <b>X509v3_delete_ext()</b> by deallocating the extension stack <i>*x</i> if it becomes empty, and in that case also setting <i>*x</i> to NULL. This is a convenience wrapper for cases in which a list of extensions is optional and should be omitted if the stack becomes empty.</p>
<p><b>X509v3_add_ext()</b> inserts extension <i>ex</i> to STACK <i>*x</i> at position <i>loc</i>. If <i>loc</i> is -1, the new extension is added to the end. A new STACK is allocated if <i>*x</i> is NULL. The passed extension <i>ex</i> is duplicated so it must be freed after use.</p>
<p><b>X509v3_add_extensions()</b> adds the list of extensions <i>exts</i> to STACK <i>*target</i>. The STACK <i>*target</i> is returned unchanged if <i>exts</i> is NULL or an empty list. Otherwise a new stack is allocated if <i>*target</i> is NULL. An extension to be added that has the same OID as a pre-existing one replaces this earlier one.</p>
<p><b>X509_get_ext_count()</b>, <b>X509_get_ext()</b>, <b>X509_get_ext_by_NID()</b>, <b>X509_get_ext_by_OBJ()</b>, <b>X509_get_ext_by_critical()</b>, <b>X509_delete_ext()</b> and <b>X509_add_ext()</b> operate on the extensions of certificate <i>x</i>. They are otherwise identical to the X509v3 functions except that <b>X509_delete_ext()</b> behaves like <b>X509v3_delete_extension()</b>.</p>
<p><b>X509_CRL_get_ext_count()</b>, <b>X509_CRL_get_ext()</b>, <b>X509_CRL_get_ext_by_NID()</b>, <b>X509_CRL_get_ext_by_OBJ()</b>, <b>X509_CRL_get_ext_by_critical()</b>, <b>X509_CRL_delete_ext()</b> and <b>X509_CRL_add_ext()</b> operate on the extensions of CRL <i>x</i>. They are otherwise identical to the X509v3 functions except that <b>X509_CRL_delete_ext()</b> behaves like <b>X509v3_delete_extension()</b>.</p>
<p><b>X509_REVOKED_get_ext_count()</b>, <b>X509_REVOKED_get_ext()</b>, <b>X509_REVOKED_get_ext_by_NID()</b>, <b>X509_REVOKED_get_ext_by_OBJ()</b>, <b>X509_REVOKED_get_ext_by_critical()</b>, <b>X509_REVOKED_delete_ext()</b> and <b>X509_REVOKED_add_ext()</b> operate on the extensions of CRL entry <i>x</i>. They are otherwise identical to the X509v3 functions except that <b>X509_REVOKED_delete_ext()</b> behaves like <b>X509v3_delete_extension()</b>.</p> <h2>NOTES</h2>
<p>These functions are used to examine stacks of extensions directly. Applications that want to parse or encode and add an extension should use the extension encode and decode functions instead, such as <b>X509_add1_ext_i2d()</b> and <b>X509_get_ext_d2i()</b>.</p>
<p>For <b>X509v3_get_ext_by_NID()</b>, <b>X509v3_get_ext_by_OBJ()</b>, <b>X509v3_get_ext_by_critical()</b> and its variants, a zero index return value is not an error since extension STACK <i>x</i> indices start from zero. These search functions start from the extension <b>after</b> the <i>lastpos</i> parameter so it should initially be set to -1. If it is set to zero, the initial extension will not be checked.</p>
<p><b>X509v3_delete_ext()</b> and its variants are a bit counter-intuitive because these functions do not free the extension they delete. They return an <b>X509_EXTENSION</b> object which must be explicitly freed using <b>X509_EXTENSION_free()</b>. <b>X509v3_delete_extension()</b> behaves similarly, but it may also deallocate the extension stack if it becomes empty, setting it to NULL.</p>
<p><b>X509v3_add_ext()</b>, <b>X509v3_add_extensions()</b> and <b>X509_add_ext()</b> ignore any <b>empty</b> values of the &quot;subjectKeyIdentifier&quot; (empty OCTET STRING) or the &quot;authorityKeyIdentifier&quot; (empty SEQUENCE) extensions. These empty values are not added to the extension list. In the case of <b>X509v3_add_extensions()</b> any previous instance of the same extension is deleted, so the call is not necessarily without side-effects in that case.</p> <h2>RETURN VALUES</h2>
<p><b>X509v3_get_ext_count()</b> returns the extension count or 0 for failure.</p>
<p><b>X509v3_get_ext()</b>, <b>X509v3_delete_ext()</b>, <b>X509v3_delete_extension()</b> and <b>X509_delete_ext()</b> return an <b>X509_EXTENSION</b> structure or NULL if an error occurs.</p>
<p><b>X509v3_get_ext_by_OBJ()</b> and <b>X509v3_get_ext_by_critical()</b> return the extension index or -1 if an error occurs.</p>
<p><b>X509v3_get_ext_by_NID()</b> returns the extension index or negative values if an error occurs.</p>
<p><b>X509v3_add_ext()</b> returns a STACK of extensions or NULL on error.</p>
<p><b>X509v3_add_extensions()</b> returns a STACK of extensions or NULL on error or if <i>*target</i> is NULL and <i>exts</i> is NULL or an empty list.</p>
<p><b>X509_add_ext()</b> returns 1 on success and 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>X509V3_get_d2i</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509v3_add_extensions()</b> was added in OpenSSL 3.4.</p>
<p><b>X509v3_delete_extension()</b> was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
