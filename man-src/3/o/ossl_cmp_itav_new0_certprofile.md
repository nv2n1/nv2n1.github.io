---
title: "OSSL_CMP_ITAV_new0_certProfile(3)"
name: "ossl_cmp_itav_new0_certprofile"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_itav_new0_certprofile/"
description: "OSSL_CMP_ITAV_create, OSSL_CMP_ITAV_set0, OSSL_CMP_ITAV_get0_type, OSSL_CMP_ITAV_get0_value, OSSL_CMP_ITAV_push0_stack_item, OSSL_CMP_ITAV_new0_certProfile, OSSL_CMP_ITAV_get0_certProfile – OSSL_CMP_ITAV utility functions"
---

<p>OSSL_CMP_ITAV_create, OSSL_CMP_ITAV_set0, OSSL_CMP_ITAV_get0_type, OSSL_CMP_ITAV_get0_value, OSSL_CMP_ITAV_push0_stack_item, OSSL_CMP_ITAV_new0_certProfile, OSSL_CMP_ITAV_get0_certProfile – OSSL_CMP_ITAV utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 OSSL_CMP_ITAV *OSSL_CMP_ITAV_create(ASN1_OBJECT *type, ASN1_TYPE *value);
 void OSSL_CMP_ITAV_set0(OSSL_CMP_ITAV *itav, ASN1_OBJECT *type,
                         ASN1_TYPE *value);
 ASN1_OBJECT *OSSL_CMP_ITAV_get0_type(const OSSL_CMP_ITAV *itav);
 ASN1_TYPE *OSSL_CMP_ITAV_get0_value(const OSSL_CMP_ITAV *itav);
 int OSSL_CMP_ITAV_push0_stack_item(STACK_OF(OSSL_CMP_ITAV) **itav_sk_p,
                                    OSSL_CMP_ITAV *itav);
 OSSL_CMP_ITAV
 *OSSL_CMP_ITAV_new0_certProfile(STACK_OF(ASN1_UTF8STRING) *certProfile);
 int OSSL_CMP_ITAV_get0_certProfile(const OSSL_CMP_ITAV *itav,
                                    STACK_OF(ASN1_UTF8STRING) **out);</code></pre><h2>DESCRIPTION</h2>
<p>ITAV is short for InfoTypeAndValue. This type is defined in RFC 9810 section 5.3.19 and Appendix F. It is used at various places in CMP messages, e.g., in the generalInfo PKIHeader field, to hold a key-value pair.</p>
<p><b>OSSL_CMP_ITAV_create()</b> creates a new <b>OSSL_CMP_ITAV</b> structure and fills it in. It combines <b>OSSL_CMP_ITAV_new()</b> and <b>OSSL_CMP_ITAV_set0()</b>.</p>
<p><b>OSSL_CMP_ITAV_set0()</b> sets the <i>itav</i> with an infoType of <i>type</i> and an infoValue of <i>value</i>. This function uses the pointers <i>type</i> and <i>value</i> internally, so they must <b>not</b> be freed up after the call.</p>
<p><b>OSSL_CMP_ITAV_get0_type()</b> returns a direct pointer to the infoType in the <i>itav</i>.</p>
<p><b>OSSL_CMP_ITAV_get0_value()</b> returns a direct pointer to the infoValue in the <i>itav</i> as generic <b>ASN1_TYPE</b> pointer.</p>
<p><b>OSSL_CMP_ITAV_push0_stack_item()</b> pushes <i>itav</i> to the stack pointed to by <i>*itav_sk_p</i>. It creates a new stack if <i>*itav_sk_p</i> points to NULL.</p>
<p><b>OSSL_CMP_ITAV_new0_certProfile()</b> creates a new <b>OSSL_CMP_ITAV</b> structure of type <b>certProfile</b> that includes the optionally given list of profile names. On success, ownership of the list is with the new <b>OSSL_CMP_ITAV</b> structure.</p>
<p><b>OSSL_CMP_ITAV_get0_certProfile()</b> on success assigns to <i>*out</i> an internal pointer to the list of certificate profile names contained in the infoValue field of <i>itav</i>. The pointer may be NULL if no profile name is included. It is an error if the infoType of <i>itav</i> is not <b>certProfile</b>.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p>
<p>OIDs to use as types in <b>OSSL_CMP_ITAV</b> can be found at &lt;https://datatracker.ietf.org/doc/html/rfc9480#section-4.2.2&gt;. The respective OpenSSL NIDs, such as <b>NID_id_it_certProfile</b>, are defined in the <i>&lt;openssl/obj_mac.h&gt;</i> header file.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_ITAV_create()</b> and <b>OSSL_CMP_ITAV_new0_certProfile()</b> return a pointer to an ITAV structure on success, or NULL on error.</p>
<p><b>OSSL_CMP_ITAV_set0()</b> does not return a value.</p>
<p><b>OSSL_CMP_ITAV_get0_type()</b> and <b>OSSL_CMP_ITAV_get0_value()</b> return the respective pointer or NULL if their input is NULL.</p>
<p><b>OSSL_CMP_ITAV_push0_stack_item()</b> and <b>OSSL_CMP_ITAV_get0_certProfile()</b> return 1 on success, 0 on error.</p> <h2>EXAMPLES</h2>
<p>The following code creates and sets a structure representing a generic InfoTypeAndValue sequence, using an OID created from text as type, and an integer as value. Afterwards, it is pushed to the <b>OSSL_CMP_CTX</b> to be later included in the requests' PKIHeader's genInfo field.</p>

<pre>    ASN1_OBJECT *type = OBJ_txt2obj(&quot;1.2.3.4.5&quot;, 1);
    if (type == NULL) ...
    ASN1_INTEGER *asn1int = ASN1_INTEGER_new();
    if (asn1int == NULL || !ASN1_INTEGER_set(asn1int, 12345)) ...
    ASN1_TYPE *val = ASN1_TYPE_new();
    if (val == NULL) ...
    ASN1_TYPE_set(val, V_ASN1_INTEGER, asn1int);
    OSSL_CMP_ITAV *itav = OSSL_CMP_ITAV_create(type, val);
    if (itav == NULL) ...
    if (!OSSL_CMP_CTX_push0_geninfo_ITAV(ctx, itav)) {
        OSSL_CMP_ITAV_free(itav); /* also frees type and val */
        ...
    }
    ...
    OSSL_CMP_CTX_free(ctx); /* also frees itav */
</pre> <h2>SEE ALSO</h2>
<p><b>OSSL_CMP_CTX_new</b>(3), <b>OSSL_CMP_CTX_free</b>(3), <b>ASN1_TYPE_set</b>(3)</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p>
<p><b>OSSL_CMP_ITAV_new0_certProfile()</b> and <b>OSSL_CMP_ITAV_get0_certProfile()</b> were added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
