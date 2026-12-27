---
title: "CMS_unsigned_add1_attr_by_OBJ(3)"
name: "cms_unsigned_add1_attr_by_obj"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_unsigned_add1_attr_by_obj/"
description: "CMS_signed_get_attr_count, CMS_signed_get_attr_by_NID, CMS_signed_get_attr_by_OBJ, CMS_signed_get_attr, CMS_signed_delete_attr, CMS_signed_add1_attr, CMS_signed_add1_attr_by_OBJ, CMS_signed_add1_attr_by_NID, CMS_signed_add1_attr_by_txt, CMS_signed_get0_data_by_OBJ, CMS_unsigned_get_attr_count, CMS_unsigned_get_attr_by_NID, CMS_unsigned_get_attr_by_OBJ, CMS_unsigned_get_attr, CMS_unsigned_delete_attr, CMS_unsigned_add1_attr, CMS_unsigned_add1_attr_by_OBJ, CMS_unsigned_add1_attr_by_NID, CMS_unsigned_add1_attr_by_txt, CMS_unsigned_get0_data_by_OBJ – CMS signed and unsigned attribute functions"
---

<p>CMS_signed_get_attr_count, CMS_signed_get_attr_by_NID, CMS_signed_get_attr_by_OBJ, CMS_signed_get_attr, CMS_signed_delete_attr, CMS_signed_add1_attr, CMS_signed_add1_attr_by_OBJ, CMS_signed_add1_attr_by_NID, CMS_signed_add1_attr_by_txt, CMS_signed_get0_data_by_OBJ, CMS_unsigned_get_attr_count, CMS_unsigned_get_attr_by_NID, CMS_unsigned_get_attr_by_OBJ, CMS_unsigned_get_attr, CMS_unsigned_delete_attr, CMS_unsigned_add1_attr, CMS_unsigned_add1_attr_by_OBJ, CMS_unsigned_add1_attr_by_NID, CMS_unsigned_add1_attr_by_txt, CMS_unsigned_get0_data_by_OBJ - CMS signed and unsigned attribute functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_signed_get_attr_count(const CMS_SignerInfo *si);
 int CMS_signed_get_attr_by_NID(const CMS_SignerInfo *si, int nid,
                                int lastpos);
 int CMS_signed_get_attr_by_OBJ(const CMS_SignerInfo *si, const ASN1_OBJECT *obj,
                                int lastpos);
 X509_ATTRIBUTE *CMS_signed_get_attr(const CMS_SignerInfo *si, int loc);
 X509_ATTRIBUTE *CMS_signed_delete_attr(CMS_SignerInfo *si, int loc);
 int CMS_signed_add1_attr(CMS_SignerInfo *si, X509_ATTRIBUTE *attr);
 int CMS_signed_add1_attr_by_OBJ(CMS_SignerInfo *si,
                                 const ASN1_OBJECT *obj, int type,
                                 const void *bytes, int len);
 int CMS_signed_add1_attr_by_NID(CMS_SignerInfo *si,
                                 int nid, int type,
                                 const void *bytes, int len);
 int CMS_signed_add1_attr_by_txt(CMS_SignerInfo *si,
                                 const char *attrname, int type,
                                 const void *bytes, int len);
 void *CMS_signed_get0_data_by_OBJ(const CMS_SignerInfo *si,
                                   const ASN1_OBJECT *oid,
                                   int lastpos, int type);
 int CMS_unsigned_get_attr_count(const CMS_SignerInfo *si);
 int CMS_unsigned_get_attr_by_NID(const CMS_SignerInfo *si, int nid,
                                  int lastpos);
 int CMS_unsigned_get_attr_by_OBJ(const CMS_SignerInfo *si,
                                  const ASN1_OBJECT *obj, int lastpos);
 X509_ATTRIBUTE *CMS_unsigned_get_attr(const CMS_SignerInfo *si, int loc);
 X509_ATTRIBUTE *CMS_unsigned_delete_attr(CMS_SignerInfo *si, int loc);
 int CMS_unsigned_add1_attr(CMS_SignerInfo *si, X509_ATTRIBUTE *attr);
 int CMS_unsigned_add1_attr_by_OBJ(CMS_SignerInfo *si,
                                   const ASN1_OBJECT *obj, int type,
                                   const void *bytes, int len);
 int CMS_unsigned_add1_attr_by_NID(CMS_SignerInfo *si,
                                   int nid, int type,
                                   const void *bytes, int len);
 int CMS_unsigned_add1_attr_by_txt(CMS_SignerInfo *si,
                                   const char *attrname, int type,
                                   const void *bytes, int len);
 void *CMS_unsigned_get0_data_by_OBJ(CMS_SignerInfo *si, ASN1_OBJECT *oid,
                                     int lastpos, int type);</code></pre><h2>DESCRIPTION</h2>
<p>CMS_signerInfo contains separate attribute lists for signed and unsigned attributes. Each <b>CMS_signed_XXX()</b> function is used for signed attributes, and each <b>CMS_unsigned_XXX()</b> function is used for unsigned attributes. Since the <b>CMS_unsigned_XXX()</b> functions work in the same way as the <b>CMS_signed_XXX()</b> equivalents, only the <b>CMS_signed_XXX()</b> functions are described below.</p>
<p><b>CMS_signed_get_attr_by_OBJ()</b> finds the location of the first matching object <i>obj</i> in the SignerInfo's <i>si</i> signed attribute list. The search starts at the position after <i>lastpos</i>. If the returned value is positive then it can be used on the next call to <b>CMS_signed_get_attr_by_OBJ()</b> as the value of <i>lastpos</i> in order to iterate through the remaining attributes. <i>lastpos</i> can be set to any negative value on the first call, in order to start searching from the start of the signed attribute list.</p>
<p><b>CMS_signed_get_attr_by_NID()</b> is similar to <b>CMS_signed_get_attr_by_OBJ()</b> except that it passes the numerical identifier (NID) <i>nid</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of NID_*.</p>
<p><b>CMS_signed_get_attr()</b> returns the <b>X509_ATTRIBUTE</b> object at index <i>loc</i> in the <i>si</i> signed attribute list. <i>loc</i> should be in the range from 0 to <b>CMS_signed_get_attr_count()</b> - 1.</p>
<p><b>CMS_signed_delete_attr()</b> removes the <b>X509_ATTRIBUTE</b> object at index <i>loc</i> in the <i>si</i> signed attribute list. An error occurs if the <i>si</i> attribute list is NULL.</p>
<p><b>CMS_signed_add1_attr()</b> pushes a copy of the passed in <b>X509_ATTRIBUTE</b> object to the <i>si</i> signed attribute list. A new signed attribute list is created if required. An error occurs if <i>attr</i> is NULL.</p>
<p><b>CMS_signed_add1_attr_by_OBJ()</b> creates a new signed <b>X509_ATTRIBUTE</b> using <b>X509_ATTRIBUTE_set1_object()</b> and <b>X509_ATTRIBUTE_set1_data()</b> to assign a new <i>obj</i> with type <i>type</i> and data <i>bytes</i> of length <i>len</i> and then pushes it to the <i>key</i> object's attribute list.</p>
<p><b>CMS_signed_add1_attr_by_NID()</b> is similar to <b>CMS_signed_add1_attr_by_OBJ()</b> except that it passes the numerical identifier (NID) <i>nid</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of NID_*.</p>
<p><b>CMS_signed_add1_attr_by_txt()</b> is similar to <b>CMS_signed_add1_attr_by_OBJ()</b> except that it passes a name <i>attrname</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of SN_* names.</p>
<p><b>CMS_signed_get0_data_by_OBJ()</b> finds the first attribute in a <i>si</i> signed attributes list that matches the <i>obj</i> starting at index <i>lastpos</i> and returns the data retrieved from the found attributes first <b>ASN1_TYPE</b> object. An error will occur if the attribute type <i>type</i> does not match the type of the <b>ASN1_TYPE</b> object OR if <i>type</i> is either <b>V_ASN1_BOOLEAN</b> or <b>V_ASN1_NULL</b> OR the attribute is not found. If <i>lastpos</i> is less than -1 then an error will occur if there are multiple objects in the signed attribute list that match <i>obj</i>. If <i>lastpos</i> is less than -2 then an error will occur if there is more than one <b>ASN1_TYPE</b> object in the found signed attribute.</p>
<p>Refer to <b>X509_ATTRIBUTE</b>(3) for information related to attributes.</p> <h2>RETURN VALUES</h2>
<p>The <b>CMS_unsigned_XXX()</b> functions return values are similar to those of the equivalent <b>CMS_signed_XXX()</b> functions.</p>
<p><b>CMS_signed_get_attr_count()</b> returns the number of signed attributes in the SignerInfo <i>si</i>, or -1 if the signed attribute list is NULL.</p>
<p><b>CMS_signed_get_attr_by_OBJ()</b> returns -1 if either the signed attribute list of <i>si</i> is empty OR if <i>obj</i> is not found, otherwise it returns the location of the <i>obj</i> in the SignerInfo's <i>si</i> signed attribute list.</p>
<p><b>CMS_signed_get_attr_by_NID()</b> is similar to <b>CMS_signed_get_attr_by_OBJ()</b> except that it returns -2 if the <i>nid</i> is not known by OpenSSL.</p>
<p><b>CMS_signed_get_attr()</b> returns either a signed <b>X509_ATTRIBUTE</b> or NULL on error.</p>
<p><b>CMS_signed_delete_attr()</b> returns either the removed signed <b>X509_ATTRIBUTE</b> or NULL if there is a error.</p>
<p><b>CMS_signed_add1_attr()</b>, <b>CMS_signed_add1_attr_by_OBJ()</b>, <b>CMS_signed_add1_attr_by_NID()</b>, <b>CMS_signed_add1_attr_by_txt()</b>, return 1 on success or 0 on error.</p>
<p><b>CMS_signed_get0_data_by_OBJ()</b> returns the data retrieved from the found signed attributes first <b>ASN1_TYPE</b> object, or NULL if an error occurs.</p> <h2>NOTES</h2>
<p>Some attributes are added automatically during the signing process.</p>
<p>Calling <b>CMS_SignerInfo_sign()</b> adds the NID_pkcs9_signingTime signed attribute.</p>
<p>Calling <b>CMS_final()</b>, <b>CMS_final_digest()</b> or <b>CMS_dataFinal()</b> adds the NID_pkcs9_messageDigest signed attribute.</p>
<p>The NID_pkcs9_contentType signed attribute is always added if the NID_pkcs9_signingTime attribute is added.</p>
<p>Calling <b>CMS_sign_ex()</b>, <b>CMS_sign_receipt()</b> or <b>CMS_add1_signer()</b> may add attributes depending on the flags parameter. See <b>CMS_add1_signer</b>(3) for more information.</p>
<p>OpenSSL applies special rules for the following attribute NIDs:</p>
<dl> 
<dt>CMS Signed Attributes</dt> 
<dd>NID_pkcs9_contentType NID_pkcs9_messageDigest NID_pkcs9_signingTime</dd> 
<dt>ESS Signed Attributes</dt> 
<dd>NID_id_smime_aa_signingCertificate NID_id_smime_aa_signingCertificateV2 NID_id_smime_aa_receiptRequest</dd> 
<dt>CMS Unsigned Attributes</dt> 
<dd>NID_pkcs9_countersignature</dd>
</dl>
<p><b>CMS_signed_add1_attr()</b>, <b>CMS_signed_add1_attr_by_OBJ()</b>, <b>CMS_signed_add1_attr_by_NID()</b>, <b>CMS_signed_add1_attr_by_txt()</b> and the equivalent <b>CMS_unsigned_add1_attrXXX()</b> functions allow duplicate attributes to be added. The attribute rules are not checked during these function calls, and are deferred until the sign or verify process (i.e. during calls to any of <b>CMS_sign_ex()</b>, <b>CMS_sign()</b>, <b>CMS_sign_receipt()</b>, <b>CMS_add1_signer()</b>, <b>CMS_Final()</b>, <b>CMS_dataFinal()</b>, <b>CMS_final_digest()</b>, <b>CMS_verify()</b>, <b>CMS_verify_receipt()</b> or <b>CMS_SignedData_verify()</b>).</p>
<p>For CMS attribute rules see RFC 5652 Section 11. For ESS attribute rules see RFC 2634 Section 1.3.4 and RFC 5035 Section 5.4.</p> <h2>SEE ALSO</h2>
<p><b>X509_ATTRIBUTE</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
