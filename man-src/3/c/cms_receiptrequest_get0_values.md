---
title: "CMS_ReceiptRequest_get0_values(3)"
name: "cms_receiptrequest_get0_values"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_receiptrequest_get0_values/"
description: "CMS_ReceiptRequest_create0_ex, CMS_ReceiptRequest_create0, CMS_add1_ReceiptRequest, CMS_get1_ReceiptRequest, CMS_ReceiptRequest_get0_values – CMS signed receipt request functions"
---

<p>CMS_ReceiptRequest_create0_ex, CMS_ReceiptRequest_create0, CMS_add1_ReceiptRequest, CMS_get1_ReceiptRequest, CMS_ReceiptRequest_get0_values – CMS signed receipt request functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ReceiptRequest *CMS_ReceiptRequest_create0_ex(
     unsigned char *id, int idlen, int allorfirst,
     STACK_OF(GENERAL_NAMES) *receiptList, STACK_OF(GENERAL_NAMES) *receiptsTo,
     OSSL_LIB_CTX *libctx);
 CMS_ReceiptRequest *CMS_ReceiptRequest_create0(
     unsigned char *id, int idlen, int allorfirst,
     STACK_OF(GENERAL_NAMES) *receiptList, STACK_OF(GENERAL_NAMES) *receiptsTo);
 int CMS_add1_ReceiptRequest(CMS_SignerInfo *si, CMS_ReceiptRequest *rr);
 int CMS_get1_ReceiptRequest(CMS_SignerInfo *si, CMS_ReceiptRequest **prr);
 void CMS_ReceiptRequest_get0_values(CMS_ReceiptRequest *rr, ASN1_STRING **pcid,
                                     int *pallorfirst,
                                     STACK_OF(GENERAL_NAMES) **plist,
                                     STACK_OF(GENERAL_NAMES) **prto);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_ReceiptRequest_create0_ex()</b> creates a signed receipt request structure. The <b>signedContentIdentifier</b> field is set using <i>id</i> and <i>idlen</i>, or it is set to 32 bytes of pseudo random data if <i>id</i> is NULL. If <i>receiptList</i> is NULL the allOrFirstTier option in <i>receiptsFrom</i> is used and set to the value of the <i>allorfirst</i> parameter. If <i>receiptList</i> is not NULL the <i>receiptList</i> option in <i>receiptsFrom</i> is used. The <i>receiptsTo</i> parameter specifies the <i>receiptsTo</i> field value. The library context <i>libctx</i> is used to find the public random generator.</p>
<p><b>CMS_ReceiptRequest_create0()</b> is similar to <b>CMS_ReceiptRequest_create0_ex()</b> but uses default values of NULL for the library context <i>libctx</i>.</p>
<p>The <b>CMS_add1_ReceiptRequest()</b> function adds a signed receipt request <b>rr</b> to SignerInfo structure <b>si</b>.</p>
<p>int <b>CMS_get1_ReceiptRequest()</b> looks for a signed receipt request in <b>si</b>, if any is found it is decoded and written to <b>prr</b>.</p>
<p><b>CMS_ReceiptRequest_get0_values()</b> retrieves the values of a receipt request. The signedContentIdentifier is copied to <b>pcid</b>. If the <b>allOrFirstTier</b> option of <b>receiptsFrom</b> is used its value is copied to <b>pallorfirst</b> otherwise the <b>receiptList</b> field is copied to <b>plist</b>. The <b>receiptsTo</b> parameter is copied to <b>prto</b>.</p> <h2>NOTES</h2>
<p>For more details of the meaning of the fields see RFC2634.</p>
<p>The contents of a signed receipt should only be considered meaningful if the corresponding CMS_ContentInfo structure can be successfully verified using <b>CMS_verify()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_ReceiptRequest_create0_ex()</b> and <b>CMS_ReceiptRequest_create0()</b> return a signed receipt request structure or NULL if an error occurred.</p>
<p><b>CMS_add1_ReceiptRequest()</b> returns 1 for success or 0 if an error occurred.</p>
<p><b>CMS_get1_ReceiptRequest()</b> returns 1 is a signed receipt request is found and decoded. It returns 0 if a signed receipt request is not present and -1 if it is present but malformed.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_sign_receipt</b>(3), <b>CMS_verify</b>(3) <b>CMS_verify_receipt</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>CMS_ReceiptRequest_create0_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
