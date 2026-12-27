---
title: "ASN1_aux_const_cb(3)"
name: "asn1_aux_const_cb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_aux_const_cb/"
description: "ASN1_AUX, ASN1_PRINT_ARG, ASN1_STREAM_ARG, ASN1_aux_cb, ASN1_aux_const_cb – ASN.1 auxiliary data"
---

<p>ASN1_AUX, ASN1_PRINT_ARG, ASN1_STREAM_ARG, ASN1_aux_cb, ASN1_aux_const_cb – ASN.1 auxiliary data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1t.h&gt;
 struct ASN1_AUX_st {
     void *app_data;
     int flags;
     int ref_offset;             /* Offset of reference value */
     int ref_lock;               /* Offset to an CRYPTO_RWLOCK */
     ASN1_aux_cb *asn1_cb;
     int enc_offset;             /* Offset of ASN1_ENCODING structure */
     ASN1_aux_const_cb *asn1_const_cb; /* for ASN1_OP_I2D_ and ASN1_OP_PRINT_ */
 };
 typedef struct ASN1_AUX_st ASN1_AUX;
 struct ASN1_PRINT_ARG_st {
     BIO *out;
     int indent;
     const ASN1_PCTX *pctx;
 };
 typedef struct ASN1_PRINT_ARG_st ASN1_PRINT_ARG;
 struct ASN1_STREAM_ARG_st {
     BIO *out;
     BIO *ndef_bio;
     unsigned char **boundary;
 };
 typedef struct ASN1_STREAM_ARG_st ASN1_STREAM_ARG;
 typedef int ASN1_aux_cb(int operation, ASN1_VALUE **in, const ASN1_ITEM *it,
                         void *exarg);
 typedef int ASN1_aux_const_cb(int operation, const ASN1_VALUE **in,
                               const ASN1_ITEM *it, void *exarg);</code></pre><h2>DESCRIPTION</h2>
<p>ASN.1 data structures can be associated with an <b>ASN1_AUX</b> object to supply additional information about the ASN.1 structure. An <b>ASN1_AUX</b> structure is associated with the structure during the definition of the ASN.1 template. For example an <b>ASN1_AUX</b> structure will be associated by using one of the various ASN.1 template definition macros that supply auxiliary information such as <b>ASN1_SEQUENCE_enc()</b>, <b>ASN1_SEQUENCE_ref()</b>, <b>ASN1_SEQUENCE_cb_const_cb()</b>, <b>ASN1_SEQUENCE_const_cb()</b>, <b>ASN1_SEQUENCE_cb()</b> or <b>ASN1_NDEF_SEQUENCE_cb()</b>.</p>
<p>An <b>ASN1_AUX</b> structure contains the following information.</p>
<dl> 
<dt><i>app_data</i></dt> 
<dd>Arbitrary application data</dd> 
<dt><i>flags</i></dt> 
<dd>Flags which indicate the auxiliary functionality supported. <p>The <b>ASN1_AFLG_REFCOUNT</b> flag indicates that objects support reference counting.</p> <p>The <b>ASN1_AFLG_ENCODING</b> flag indicates that the original encoding of the object will be saved.</p> <p>The <b>ASN1_AFLG_BROKEN</b> flag is a work around for broken encoders where the sequence length value may not be correct. This should generally not be used.</p> <p>The <b>ASN1_AFLG_CONST_CB</b> flag indicates that the &quot;const&quot; form of the <b>ASN1_AUX</b> callback should be used in preference to the non-const form.</p> </dd> 
<dt><i>ref_offset</i></dt> 
<dd>If the <b>ASN1_AFLG_REFCOUNT</b> flag is set then this value is assumed to be an offset into the <b>ASN1_VALUE</b> structure where a <b>CRYPTO_REF_COUNT</b> may be found for the purposes of reference counting.</dd> 
<dt><i>ref_lock</i></dt> 
<dd>If the <b>ASN1_AFLG_REFCOUNT</b> flag is set then this value is assumed to be an offset into the <b>ASN1_VALUE</b> structure where a <b>CRYPTO_RWLOCK</b> may be found for the purposes of reference counting.</dd> 
<dt><i>asn1_cb</i></dt> 
<dd>A callback that will be invoked at various points during the processing of the <b>ASN1_VALUE</b>. See below for further details.</dd> 
<dt><i>enc_offset</i></dt> 
<dd>Offset into the <b>ASN1_VALUE</b> object where the original encoding of the object will be saved if the <b>ASN1_AFLG_ENCODING</b> flag has been set.</dd> 
<dt><i>asn1_const_cb</i></dt> 
<dd>A callback that will be invoked at various points during the processing of the <b>ASN1_VALUE</b>. This is used in preference to the <i>asn1_cb</i> callback if the <b>ASN1_AFLG_CONST_CB</b> flag is set. See below for further details.</dd>
</dl>
<p>During the processing of an <b>ASN1_VALUE</b> object the callbacks set via <i>asn1_cb</i> or <i>asn1_const_cb</i> will be invoked as a result of various events indicated via the <i>operation</i> parameter. The value of <i>*in</i> will be the <b>ASN1_VALUE</b> object being processed based on the template in <i>it</i>. An additional operation specific parameter may be passed in <i>exarg</i>. The currently supported operations are as follows. Unless noted otherwise below, the callbacks should return a positive value on success and zero on error; some operations recognise additional return values, and a few do not consult the return value at all.</p>
<dl> 
<dt><b>ASN1_OP_NEW_PRE</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure prior to an <b>ASN1_VALUE</b> object being allocated. The callback may allocate the <b>ASN1_VALUE</b> itself and store it in <i>*pval</i>. If it does so it should return 2 from the callback. On error it should return 0.</dd> 
<dt><b>ASN1_OP_NEW_POST</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure after an <b>ASN1_VALUE</b> object has been allocated. The allocated object is in <i>*pval</i>.</dd> 
<dt><b>ASN1_OP_FREE_PRE</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately before an <b>ASN1_VALUE</b> is freed. If the callback originally constructed the <b>ASN1_VALUE</b> via <b>ASN1_OP_NEW_PRE</b> then it should free it at this point and return 2; the caller will then skip its normal freeing. Any other return value (including zero) causes the caller to proceed with normal freeing; the hook cannot signal an error.</dd> 
<dt><b>ASN1_OP_FREE_POST</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately after <b>ASN1_VALUE</b> sub-structures are freed. The caller does not consult the return value from this hook.</dd> 
<dt><b>ASN1_OP_D2I_PRE</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately before a &quot;d2i&quot; operation for the <b>ASN1_VALUE</b>.</dd> 
<dt><b>ASN1_OP_D2I_POST</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately after a &quot;d2i&quot; operation for the <b>ASN1_VALUE</b>.</dd> 
<dt><b>ASN1_OP_I2D_PRE</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately before a &quot;i2d&quot; operation for the <b>ASN1_VALUE</b>.</dd> 
<dt><b>ASN1_OP_I2D_POST</b></dt> 
<dd>Invoked when processing a <b>CHOICE</b>, <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately after a &quot;i2d&quot; operation for the <b>ASN1_VALUE</b>.</dd> 
<dt><b>ASN1_OP_PRINT_PRE</b></dt> 
<dd>Invoked when processing a <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately before printing the <b>ASN1_VALUE</b>. The <i>exarg</i> argument will be a pointer to an <b>ASN1_PRINT_ARG</b> structure (see below). If the callback has fully printed the value itself it should return 2; the caller will then skip the per-field printing loop and the matching <b>ASN1_OP_PRINT_POST</b> callback. Return zero on error or any other positive value to continue with normal printing.</dd> 
<dt><b>ASN1_OP_PRINT_POST</b></dt> 
<dd>Invoked when processing a <b>SEQUENCE</b> or <b>NDEF_SEQUENCE</b> structure immediately after printing the <b>ASN1_VALUE</b>. The <i>exarg</i> argument will be a pointer to an <b>ASN1_PRINT_ARG</b> structure (see below).</dd> 
<dt><b>ASN1_OP_STREAM_PRE</b></dt> 
<dd>Invoked immediately prior to streaming the <b>ASN1_VALUE</b> data using indefinite length encoding. The <i>exarg</i> argument will be a pointer to a <b>ASN1_STREAM_ARG</b> structure (see below).</dd> 
<dt><b>ASN1_OP_STREAM_POST</b></dt> 
<dd>Invoked immediately after streaming the <b>ASN1_VALUE</b> data using indefinite length encoding. The <i>exarg</i> argument will be a pointer to a <b>ASN1_STREAM_ARG</b> structure (see below).</dd> 
<dt><b>ASN1_OP_DETACHED_PRE</b></dt> 
<dd>Invoked immediately prior to processing the <b>ASN1_VALUE</b> data as a &quot;detached&quot; value (as used in CMS and PKCS7). The <i>exarg</i> argument will be a pointer to a <b>ASN1_STREAM_ARG</b> structure (see below).</dd> 
<dt><b>ASN1_OP_DETACHED_POST</b></dt> 
<dd>Invoked immediately after processing the <b>ASN1_VALUE</b> data as a &quot;detached&quot; value (as used in CMS and PKCS7). The <i>exarg</i> argument will be a pointer to a <b>ASN1_STREAM_ARG</b> structure (see below).</dd> 
<dt><b>ASN1_OP_DUP_PRE</b></dt> 
<dd>Invoked immediate prior to an ASN1_VALUE being duplicated via a call to <b>ASN1_item_dup()</b>.</dd> 
<dt><b>ASN1_OP_DUP_POST</b></dt> 
<dd>Invoked immediate after to an ASN1_VALUE has been duplicated via a call to <b>ASN1_item_dup()</b>.</dd> 
<dt><b>ASN1_OP_GET0_LIBCTX</b></dt> 
<dd>Invoked in order to obtain the <b>OSSL_LIB_CTX</b> associated with an <b>ASN1_VALUE</b> if any. A pointer to an <b>OSSL_LIB_CTX</b> should be stored in <i>*exarg</i> if such a value exists.</dd> 
<dt><b>ASN1_OP_GET0_PROPQ</b></dt> 
<dd>Invoked in order to obtain the property query string associated with an <b>ASN1_VALUE</b> if any. A pointer to the property query string should be stored in <i>*exarg</i> if such a value exists.</dd>
</dl>
<p>An <b>ASN1_PRINT_ARG</b> object is used during processing of <b>ASN1_OP_PRINT_PRE</b> and <b>ASN1_OP_PRINT_POST</b> callback operations. It contains the following information.</p>
<dl> 
<dt><i>out</i></dt> 
<dd>The <b>BIO</b> being used to print the data out.</dd> 
<dt><i>ndef_bio</i></dt> 
<dd>The current number of indent spaces that should be used for printing this data.</dd> 
<dt><i>pctx</i></dt> 
<dd>The context for the <b>ASN1_PCTX</b> operation.</dd>
</dl>
<p>An <b>ASN1_STREAM_ARG</b> object is used during processing of <b>ASN1_OP_STREAM_PRE</b>, <b>ASN1_OP_STREAM_POST</b>, <b>ASN1_OP_DETACHED_PRE</b> and <b>ASN1_OP_DETACHED_POST</b> callback operations. It contains the following information.</p>
<dl> 
<dt><i>out</i></dt> 
<dd>The <b>BIO</b> to stream through</dd> 
<dt><i>ndef_bio</i></dt> 
<dd>The <b>BIO</b> with filters appended</dd> 
<dt><i>boundary</i></dt> 
<dd>The streaming I/O boundary.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>In general the callbacks return zero on error and a positive value on success. Several operations have additional or different return-value semantics, summarised here:</p>
<ul> <li><b>ASN1_OP_NEW_PRE</b> recognises a return of 2, meaning that the callback has allocated the <b>ASN1_VALUE</b> itself and normal allocation should be skipped.</li> <li><b>ASN1_OP_FREE_PRE</b> recognises a return of 2, meaning that the callback has freed the <b>ASN1_VALUE</b> itself and normal freeing should be skipped. Other return values (including zero) cause normal freeing to proceed; the hook cannot signal an error.</li> <li><b>ASN1_OP_FREE_POST</b>'s return value is not consulted by the caller.</li> <li><b>ASN1_OP_PRINT_PRE</b> recognises a return of 2, meaning that the callback has printed the value itself; the caller will skip the per-field printing loop and the matching <b>ASN1_OP_PRINT_POST</b> invocation.</li> <li><b>ASN1_OP_STREAM_PRE</b>, <b>ASN1_OP_STREAM_POST</b>, <b>ASN1_OP_DETACHED_PRE</b>, and <b>ASN1_OP_DETACHED_POST</b> treat any non-positive return value (zero or negative) as an error.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>ASN1_item_new_ex</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>ASN1_aux_const_cb()</b> callback and the <b>ASN1_OP_GET0_LIBCTX</b> and <b>ASN1_OP_GET0_PROPQ</b> operation types were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
