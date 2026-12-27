---
title: "EC_GROUP_new_from_ecpkparameters(3)"
name: "ec_group_new_from_ecpkparameters"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_group_new_from_ecpkparameters/"
description: "EC_GROUP_get_ecparameters, EC_GROUP_get_ecpkparameters, EC_GROUP_new_from_params, EC_GROUP_to_params, EC_GROUP_new_from_ecparameters, EC_GROUP_new_from_ecpkparameters, EC_GROUP_new, EC_GROUP_free, EC_GROUP_clear_free, EC_GROUP_new_curve_GFp, EC_GROUP_new_curve_GF2m, EC_GROUP_new_by_curve_name_ex, EC_GROUP_new_by_curve_name, EC_GROUP_set_curve, EC_GROUP_get_curve, EC_GROUP_set_curve_GFp, EC_GROUP_get_curve_GFp, EC_GROUP_set_curve_GF2m, EC_GROUP_get_curve_GF2m, EC_get_builtin_curves, OSSL_EC_curve_nid2name, EC_curve_nid2nist, EC_curve_nist2nid – Functions for creating and destroying EC_GROUP objects"
---

<p>EC_GROUP_get_ecparameters, EC_GROUP_get_ecpkparameters, EC_GROUP_new_from_params, EC_GROUP_to_params, EC_GROUP_new_from_ecparameters, EC_GROUP_new_from_ecpkparameters, EC_GROUP_new, EC_GROUP_free, EC_GROUP_clear_free, EC_GROUP_new_curve_GFp, EC_GROUP_new_curve_GF2m, EC_GROUP_new_by_curve_name_ex, EC_GROUP_new_by_curve_name, EC_GROUP_set_curve, EC_GROUP_get_curve, EC_GROUP_set_curve_GFp, EC_GROUP_get_curve_GFp, EC_GROUP_set_curve_GF2m, EC_GROUP_get_curve_GF2m, EC_get_builtin_curves, OSSL_EC_curve_nid2name, EC_curve_nid2nist, EC_curve_nist2nid - Functions for creating and destroying EC_GROUP objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ec.h&gt;
 EC_GROUP *EC_GROUP_new_from_params(const OSSL_PARAM params[],
                                    OSSL_LIB_CTX *libctx, const char *propq);
 OSSL_PARAM *EC_GROUP_to_params(const EC_GROUP *group, OSSL_LIB_CTX *libctx,
                                const char *propq, BN_CTX *bnctx);
 EC_GROUP *EC_GROUP_new_from_ecparameters(const ECPARAMETERS *params);
 EC_GROUP *EC_GROUP_new_from_ecpkparameters(const ECPKPARAMETERS *params);
 void EC_GROUP_free(EC_GROUP *group);
 EC_GROUP *EC_GROUP_new_curve_GFp(const BIGNUM *p, const BIGNUM *a,
                                  const BIGNUM *b, BN_CTX *ctx);
 EC_GROUP *EC_GROUP_new_curve_GF2m(const BIGNUM *p, const BIGNUM *a,
                                   const BIGNUM *b, BN_CTX *ctx);
 EC_GROUP *EC_GROUP_new_by_curve_name_ex(OSSL_LIB_CTX *libctx, const char *propq,
                                         int nid);
 EC_GROUP *EC_GROUP_new_by_curve_name(int nid);
 int EC_GROUP_set_curve(EC_GROUP *group, const BIGNUM *p, const BIGNUM *a,
                        const BIGNUM *b, BN_CTX *ctx);
 int EC_GROUP_get_curve(const EC_GROUP *group, BIGNUM *p, BIGNUM *a, BIGNUM *b,
                        BN_CTX *ctx);
 ECPARAMETERS *EC_GROUP_get_ecparameters(const EC_GROUP *group,
                                         ECPARAMETERS *params);
 ECPKPARAMETERS *EC_GROUP_get_ecpkparameters(const EC_GROUP *group,
                                             ECPKPARAMETERS *params);
 size_t EC_get_builtin_curves(EC_builtin_curve *r, size_t nitems);
 const char *OSSL_EC_curve_nid2name(int nid);
 const char *EC_curve_nid2nist(int nid);
 int EC_curve_nist2nid(const char *name);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> EC_GROUP *EC_GROUP_new(const EC_METHOD *meth);
 void EC_GROUP_clear_free(EC_GROUP *group);
 int EC_GROUP_set_curve_GFp(EC_GROUP *group, const BIGNUM *p,
                            const BIGNUM *a, const BIGNUM *b, BN_CTX *ctx);
 int EC_GROUP_get_curve_GFp(const EC_GROUP *group, BIGNUM *p,
                            BIGNUM *a, BIGNUM *b, BN_CTX *ctx);
 int EC_GROUP_set_curve_GF2m(EC_GROUP *group, const BIGNUM *p,
                             const BIGNUM *a, const BIGNUM *b, BN_CTX *ctx);
 int EC_GROUP_get_curve_GF2m(const EC_GROUP *group, BIGNUM *p,
                             BIGNUM *a, BIGNUM *b, BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Within the library there are two forms of elliptic curve that are of interest. The first form is those defined over the prime field Fp. The elements of Fp are the integers 0 to p-1, where p is a prime number. This gives us a revised elliptic curve equation as follows:</p>
<p>y^2 mod p = x^3 +ax + b mod p</p>
<p>The second form is those defined over a binary field F2^m where the elements of the field are integers of length at most m bits. For this form the elliptic curve equation is modified to:</p>
<p>y^2 + xy = x^3 + ax^2 + b (where b != 0)</p>
<p>Operations in a binary field are performed relative to an <b>irreducible polynomial</b>. All such curves with OpenSSL use a trinomial or a pentanomial for this parameter.</p>
<p>Although deprecated since OpenSSL 3.0 and should no longer be used, a new curve can be constructed by calling <b>EC_GROUP_new()</b>, using the implementation provided by <i>meth</i> (see <b>EC_GFp_simple_method</b>(3)) and associated with the library context <i>ctx</i> (see <b>OSSL_LIB_CTX</b>(3)). The <i>ctx</i> parameter may be NULL in which case the default library context is used. It is then necessary to call <b>EC_GROUP_set_curve()</b> to set the curve parameters. Applications should instead use one of the other EC_GROUP_new_* constructors.</p>
<p><b>EC_GROUP_new_from_params()</b> creates a group with parameters specified by <i>params</i>. The library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)) and property query string <i>propq</i> are used to fetch algorithms from providers. <i>params</i> may be either a list of explicit params or a named group, The values for <i>ctx</i> and <i>propq</i> may be NULL. The <i>params</i> that can be used are described in <b>EVP_PKEY-EC</b>(7).</p>
<p>EC_GROUP_to_params creates an OSSL_PARAM array with the corresponding parameters describing the given EC_GROUP. The resulting parameters may contain parameters describing a named or explicit curve depending on the EC_GROUP. The library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)) and property query string <i>propq</i> are used to fetch algorithms from providers. <i>bnctx</i> is an optional preallocated BN_CTX (to save the overhead of allocating and freeing the structure in a loop). The values for <i>libctx</i>, <i>propq</i> and <i>bnctx</i> may be NULL. The caller is responsible for freeing the OSSL_PARAM pointer returned.</p>
<p><b>EC_GROUP_new_from_ecparameters()</b> will create a group from the specified <i>params</i> and <b>EC_GROUP_new_from_ecpkparameters()</b> will create a group from the specific PK <i>params</i>.</p>
<p><b>EC_GROUP_set_curve()</b> sets the curve parameters <i>p</i>, <i>a</i> and <i>b</i>. For a curve over Fp <i>p</i> is the prime for the field. For a curve over F2^m <i>p</i> represents the irreducible polynomial - each bit represents a term in the polynomial. Therefore, there will either be three or five bits set dependent on whether the polynomial is a trinomial or a pentanomial. In either case, <i>a</i> and <i>b</i> represents the coefficients a and b from the relevant equation introduced above.</p>
<p><b>EC_group_get_curve()</b> obtains the previously set curve parameters.</p>
<p><b>EC_GROUP_set_curve_GFp()</b> and <b>EC_GROUP_set_curve_GF2m()</b> are synonyms for <b>EC_GROUP_set_curve()</b>. They are defined for backwards compatibility only and should not be used.</p>
<p><b>EC_GROUP_get_curve_GFp()</b> and <b>EC_GROUP_get_curve_GF2m()</b> are synonyms for <b>EC_GROUP_get_curve()</b>. They are defined for backwards compatibility only and should not be used.</p>
<p>The functions <b>EC_GROUP_new_curve_GFp()</b> and <b>EC_GROUP_new_curve_GF2m()</b> are shortcuts for calling <b>EC_GROUP_new()</b> and then the <b>EC_GROUP_set_curve()</b> function. An appropriate default implementation method will be used.</p>
<p>Whilst the library can be used to create any curve using the functions described above, there are also a number of predefined curves that are available. In order to obtain a list of all of the predefined curves, call the function <b>EC_get_builtin_curves()</b>. The parameter <i>r</i> should be an array of EC_builtin_curve structures of size <i>nitems</i>. The function will populate the <i>r</i> array with information about the built-in curves. If <i>nitems</i> is less than the total number of curves available, then the first <i>nitems</i> curves will be returned. Otherwise the total number of curves will be provided. The return value is the total number of curves available (whether that number has been populated in <i>r</i> or not). Passing a NULL <i>r</i>, or setting <i>nitems</i> to 0 will do nothing other than return the total number of curves available. The EC_builtin_curve structure is defined as follows:</p>

<pre> typedef struct {
        int nid;
        const char *comment;
        } EC_builtin_curve;
</pre>
<p>Each EC_builtin_curve item has a unique integer id (<i>nid</i>), and a human readable comment string describing the curve.</p>
<p>In order to construct a built-in curve use the function <b>EC_GROUP_new_by_curve_name_ex()</b> and provide the <i>nid</i> of the curve to be constructed, the associated library context to be used in <i>ctx</i> (see <b>OSSL_LIB_CTX</b>(3)) and any property query string in <i>propq</i>. The <i>ctx</i> value may be NULL in which case the default library context is used. The <i>propq</i> value may also be NULL.</p>
<p><b>EC_GROUP_new_by_curve_name()</b> is the same as <b>EC_GROUP_new_by_curve_name_ex()</b> except that the default library context is always used along with a NULL property query string.</p>
<p><b>EC_GROUP_free()</b> frees the memory associated with the EC_GROUP. If <i>group</i> is NULL nothing is done.</p>
<p><b>EC_GROUP_clear_free()</b> is deprecated: it was meant to destroy any sensitive data held within the EC_GROUP and then free its memory, but since all the data stored in the EC_GROUP is public anyway, this function is unnecessary. Its use can be safely replaced with <b>EC_GROUP_free()</b>. If <i>group</i> is NULL nothing is done.</p>
<p><b>OSSL_EC_curve_nid2name()</b> converts a curve <i>nid</i> into the corresponding name.</p>
<p><b>EC_curve_nid2nist()</b> converts a curve <i>nid</i> into the corresponding NIST name. NIST names are standardized curve names defined by NIST, such as &quot;P-192&quot;, &quot;P-224&quot;, &quot;P-256&quot;, &quot;P-384&quot;, and &quot;P-521&quot; for prime field curves, and &quot;B-163&quot;, &quot;B-233&quot;, &quot;B-283&quot;, &quot;B-409&quot;, &quot;B-571&quot;, &quot;K-163&quot;, &quot;K-233&quot;, &quot;K-283&quot;, &quot;K-409&quot;, and &quot;K-571&quot; for binary field curves. If the curve specified by <i>nid</i> does not have a NIST name, this function returns NULL.</p>
<p><b>EC_curve_nist2nid()</b> converts a NIST curve name <i>name</i> to the corresponding NID. The <i>name</i> argument should be a string containing a NIST curve name such as &quot;P-256&quot; or &quot;B-163&quot;. If the name does not correspond to a known NIST curve, this function returns NID_undef.</p> <h2>RETURN VALUES</h2>
<p>All EC_GROUP_new* functions return a pointer to the newly constructed group, or NULL on error.</p>
<p><b>EC_get_builtin_curves()</b> returns the number of built-in curves that are available.</p>
<p><b>EC_GROUP_set_curve_GFp()</b>, <b>EC_GROUP_get_curve_GFp()</b>, <b>EC_GROUP_set_curve_GF2m()</b>, <b>EC_GROUP_get_curve_GF2m()</b> return 1 on success or 0 on error.</p>
<p><b>OSSL_EC_curve_nid2name()</b> returns a character string constant, or NULL on error.</p>
<p><b>EC_curve_nid2nist()</b> returns a pointer to a constant string containing the NIST name for the specified curve, or NULL if the curve does not have a NIST name.</p>
<p><b>EC_curve_nist2nid()</b> returns the NID of the curve with the given NIST name, or NID_undef if the name does not correspond to a known NIST curve.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>EC_GROUP_copy</b>(3), <b>EC_POINT_new</b>(3), <b>EC_POINT_add</b>(3), <b>EC_KEY_new</b>(3), <b>EC_GFp_simple_method</b>(3), <b>d2i_ECPKParameters</b>(3), <b>OSSL_LIB_CTX</b>(3), <b>EVP_PKEY-EC</b>(7)</p> <h2>HISTORY</h2>
<p><b>EC_GROUP_to_params()</b> was added in OpenSSL 3.2.</p>
<ul> <li><b>EC_GROUP_new()</b> was deprecated in OpenSSL 3.0. <p><b>EC_GROUP_new_by_curve_name_ex()</b> and <b>EC_GROUP_new_from_params()</b> were added in OpenSSL 3.0.</p> </li> <li><b>EC_GROUP_clear_free()</b> was deprecated in OpenSSL 3.0; use <b>EC_GROUP_free()</b> instead.</li> <li>   <pre> EC_GROUP_set_curve_GFp(), EC_GROUP_get_curve_GFp(),
 EC_GROUP_set_curve_GF2m() and EC_GROUP_get_curve_GF2m() were deprecated in
 OpenSSL 3.0; use EC_GROUP_set_curve() and EC_GROUP_get_curve() instead.
    </pre> </li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
