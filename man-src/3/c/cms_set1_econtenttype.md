---
title: "CMS_set1_eContentType(3)"
name: "cms_set1_econtenttype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_set1_econtenttype/"
description: "CMS_get0_type, CMS_set1_eContentType, CMS_get0_eContentType, CMS_get0_content – get and set CMS content types and content"
---

<p>CMS_get0_type, CMS_set1_eContentType, CMS_get0_eContentType, CMS_get0_content – get and set CMS content types and content</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 const ASN1_OBJECT *CMS_get0_type(const CMS_ContentInfo *cms);
 int CMS_set1_eContentType(CMS_ContentInfo *cms, const ASN1_OBJECT *oid);
 const ASN1_OBJECT *CMS_get0_eContentType(CMS_ContentInfo *cms);
 ASN1_OCTET_STRING **CMS_get0_content(CMS_ContentInfo *cms);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_get0_type()</b> returns the content type of a CMS_ContentInfo structure as an ASN1_OBJECT pointer. An application can then decide how to process the CMS_ContentInfo structure based on this value.</p>
<p><b>CMS_set1_eContentType()</b> sets the embedded content type of a CMS_ContentInfo structure. It should be called with CMS functions (such as <b>CMS_sign</b>(3), <b>CMS_encrypt</b>(3)) with the <b>CMS_PARTIAL</b> flag and <b>before</b> the structure is finalised, otherwise the results are undefined.</p>
<p>ASN1_OBJECT *<b>CMS_get0_eContentType()</b> returns a pointer to the embedded content type.</p>
<p><b>CMS_get0_content()</b> returns a pointer to the <b>ASN1_OCTET_STRING</b> pointer containing the embedded content.</p> <h2>NOTES</h2>
<p>As the <b>0</b> implies <b>CMS_get0_type()</b>, <b>CMS_get0_eContentType()</b> and <b>CMS_get0_content()</b> return internal pointers which should <b>not</b> be freed up. <b>CMS_set1_eContentType()</b> copies the supplied OID and it <b>should</b> be freed up after use.</p>
<p>The <b>ASN1_OBJECT</b> values returned can be converted to an integer <b>NID</b> value using <b>OBJ_obj2nid()</b>. For the currently supported content types the following values are returned:</p>

<pre> NID_pkcs7_data
 NID_pkcs7_signed
 NID_pkcs7_digest
 NID_id_smime_ct_compressedData:
 NID_pkcs7_encrypted
 NID_pkcs7_enveloped
</pre>
<p>The return value of <b>CMS_get0_content()</b> is a pointer to the <b>ASN1_OCTET_STRING</b> content pointer. That means that for example:</p>

<pre> ASN1_OCTET_STRING **pconf = CMS_get0_content(cms);
</pre>
<p><b>*pconf</b> could be NULL if there is no embedded content. Applications can access, modify or create the embedded content in a <b>CMS_ContentInfo</b> structure using this function. Applications usually will not need to modify the embedded content as it is normally set by higher level functions.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_get0_type()</b> and <b>CMS_get0_eContentType()</b> return an ASN1_OBJECT structure.</p>
<p><b>CMS_set1_eContentType()</b> returns 1 for success or 0 if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
