---
title: "OSSL_SELF_TEST_oncorrupt_byte(3)"
name: "ossl_self_test_oncorrupt_byte"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_self_test_oncorrupt_byte/"
description: "OSSL_SELF_TEST_new, OSSL_SELF_TEST_free, OSSL_SELF_TEST_onbegin, OSSL_SELF_TEST_oncorrupt_byte, OSSL_SELF_TEST_onend – functionality to trigger a callback during a self test"
---

<p>OSSL_SELF_TEST_new, OSSL_SELF_TEST_free, OSSL_SELF_TEST_onbegin, OSSL_SELF_TEST_oncorrupt_byte, OSSL_SELF_TEST_onend – functionality to trigger a callback during a self test</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/self_test.h&gt;
 OSSL_SELF_TEST *OSSL_SELF_TEST_new(OSSL_CALLBACK *cb, void *cbarg);
 void OSSL_SELF_TEST_free(OSSL_SELF_TEST *st);
 void OSSL_SELF_TEST_onbegin(OSSL_SELF_TEST *st, const char *type,
                             const char *desc);
 int OSSL_SELF_TEST_oncorrupt_byte(OSSL_SELF_TEST *st, unsigned char *bytes);
 void OSSL_SELF_TEST_onend(OSSL_SELF_TEST *st, int ret);</code></pre><h2>DESCRIPTION</h2>
<p>These methods are intended for use by provider implementers, to display diagnostic information during self testing.</p>
<p><b>OSSL_SELF_TEST_new()</b> allocates an opaque <b>OSSL_SELF_TEST</b> object that has a callback and callback argument associated with it.</p>
<p>The callback <i>cb</i> may be triggered multiple times by a self test to indicate different phases.</p>
<p><b>OSSL_SELF_TEST_free()</b> frees the space allocated by <b>OSSL_SELF_TEST_new()</b>. If the argument is NULL, nothing is done.</p>
<p><b>OSSL_SELF_TEST_onbegin()</b> may be inserted at the start of a block of self test code. It can be used for diagnostic purposes. If this method is called the callback <i>cb</i> will receive the following <b>OSSL_PARAM</b>(3) object.</p>
<dl> 
<dt>&quot;st-phase&quot; (<b>OSSL_PROV_PARAM_SELF_TEST_PHASE</b>) &lt;UTF8 string&gt;</dt> 
<dd>The value is the string &quot;Start&quot;</dd>
</dl>
<p><b>OSSL_SELF_TEST_oncorrupt_byte()</b> may be inserted just after the known answer is calculated, but before the self test compares the result. The first byte in the passed in array of <i>bytes</i> will be corrupted if the callback returns 0, otherwise it leaves the array unaltered. It can be used for failure testing. The <i>type</i> and <i>desc</i> can be used to identify an individual self test to target for failure testing. If this method is called the callback <i>cb</i> will receive the following <b>OSSL_PARAM</b>(3) object.</p>
<dl> 
<dt>&quot;st-phase&quot; (<b>OSSL_PROV_PARAM_SELF_TEST_PHASE</b>) &lt;UTF8 string&gt;</dt> 
<dd>The value is the string &quot;Corrupt&quot;</dd>
</dl>
<p><b>OSSL_SELF_TEST_onend()</b> may be inserted at the end of a block of self test code just before cleanup to indicate if the test passed or failed. It can be used for diagnostic purposes. If this method is called the callback <i>cb</i> will receive the following <b>OSSL_PARAM</b>(3) object.</p>
<dl> 
<dt>&quot;st-phase&quot; (<b>OSSL_PROV_PARAM_SELF_TEST_PHASE</b>) &lt;UTF8 string&gt;</dt> 
<dd>The value of the string is &quot;Pass&quot; if <i>ret</i> is non zero, otherwise it has the value &quot;Fail&quot;.</dd>
</dl>
<p>After the callback <i>cb</i> has been called the values that were set by <b>OSSL_SELF_TEST_onbegin()</b> for <i>type</i> and <i>desc</i> are set to the value &quot;None&quot;.</p>
<p>If <b>OSSL_SELF_TEST_onbegin()</b>, <b>OSSL_SELF_TEST_oncorrupt_byte()</b> or <b>OSSL_SELF_TEST_onend()</b> is called the following additional <b>OSSL_PARAM</b>(3) are passed to the callback.</p>
<dl> 
<dt>&quot;st-type&quot; (<b>OSSL_PROV_PARAM_SELF_TEST_TYPE</b>) &lt;UTF8 string&gt;</dt> 
<dd>The value is setup by the <i>type</i> passed to <b>OSSL_SELF_TEST_onbegin()</b>. This allows the callback to identify the type of test being run.</dd> 
<dt>&quot;st-desc&quot; (<b>OSSL_PROV_PARAM_SELF_TEST_DESC</b>) &lt;UTF8 string&gt;</dt> 
<dd>The value is setup by the <i>type</i> passed to <b>OSSL_SELF_TEST_onbegin()</b>. This allows the callback to identify the sub category of the test being run.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>OSSL_SELF_TEST_new()</b> returns the allocated <b>OSSL_SELF_TEST</b> object, or NULL if it fails.</p>
<p><b>OSSL_SELF_TEST_oncorrupt_byte()</b> returns 1 if corruption occurs, otherwise it returns 0.</p> <h2>EXAMPLES</h2>
<p>A single self test could be set up in the following way:</p>

<pre>    OSSL_SELF_TEST *st = NULL;
    OSSL_CALLBACK *cb;
    void *cbarg;
    int ok = 0;
    unsigned char out[EVP_MAX_MD_SIZE];
    unsigned int out_len = 0;
    EVP_MD_CTX *ctx = EVP_MD_CTX_new();
    EVP_MD *md = EVP_MD_fetch(libctx, t-&gt;algorithm, NULL);
    /*
     * Retrieve the callback - will be NULL if not set by the application via
     * OSSL_SELF_TEST_set_callback().
     */
    OSSL_SELF_TEST_get_callback(libctx, &amp;cb, &amp;cbarg);
    st = OSSL_SELF_TEST_new(cb, cb_arg);
    /* Trigger the optional callback */
    OSSL_SELF_TEST_onbegin(st, OSSL_SELF_TEST_TYPE_KAT_DIGEST,
                           OSSL_SELF_TEST_DESC_MD_SHA2);
    if (!EVP_DigestInit_ex(ctx, md, NULL)
        || !EVP_DigestUpdate(ctx, pt, pt_len)
        || !EVP_DigestFinal(ctx, out, &amp;out_len))
        goto err;
    /* Optional corruption - If the application callback returns 0 */
    OSSL_SELF_TEST_oncorrupt_byte(st, out);
    if (out_len != t-&gt;expected_len
        || memcmp(out, t-&gt;expected, out_len) != 0)
        goto err;
    ok = 1;
  err:
    OSSL_SELF_TEST_onend(st, ok);
    EVP_MD_free(md);
    EVP_MD_CTX_free(ctx);
</pre>
<p>Multiple self test's can be set up in a similar way by repeating the pattern of <b>OSSL_SELF_TEST_onbegin()</b>, <b>OSSL_SELF_TEST_oncorrupt_byte()</b>, <b>OSSL_SELF_TEST_onend()</b> for each test.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_SELF_TEST_set_callback</b>(3), <b>openssl-core.h</b>(7), <b>OSSL_PROVIDER-FIPS</b>(7)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
