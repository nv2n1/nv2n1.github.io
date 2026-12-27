---
title: "OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority(3)"
name: "ossl_ietf_attr_syntax_set0_policyauthority"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_ietf_attr_syntax_set0_policyauthority/"
description: "OSSL_IETF_ATTR_SYNTAX, OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority, OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority, OSSL_IETF_ATTR_SYNTAX_get_value_num, OSSL_IETF_ATTR_SYNTAX_get0_value, OSSL_IETF_ATTR_SYNTAX_add1_value – Accessors and setters for OSSL_IETF_ATTR_SYNTAX"
---

<p>OSSL_IETF_ATTR_SYNTAX, OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority, OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority, OSSL_IETF_ATTR_SYNTAX_get_value_num, OSSL_IETF_ATTR_SYNTAX_get0_value, OSSL_IETF_ATTR_SYNTAX_add1_value - Accessors and setters for OSSL_IETF_ATTR_SYNTAX</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 typedef struct OSSL_IETF_ATTR_SYNTAX_st OSSL_IETF_ATTR_SYNTAX;
 const GENERAL_NAMES *
 OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority(const OSSL_IETF_ATTR_SYNTAX *a);
 void OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority(OSSL_IETF_ATTR_SYNTAX *a,
                                                 GENERAL_NAMES *names);
 int OSSL_IETF_ATTR_SYNTAX_get_value_num(const OSSL_IETF_ATTR_SYNTAX *a);
 void *OSSL_IETF_ATTR_SYNTAX_get0_value(const OSSL_IETF_ATTR_SYNTAX *a,
                                        int ind, int *type);
 int OSSL_IETF_ATTR_SYNTAX_add1_value(OSSL_IETF_ATTR_SYNTAX *a, int type,
                                      void *data);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX</b> is an opaque structure that represents the IetfAttrSyntax type defined in RFC 5755 (Section 4.4) for use as an AttributeValue.</p>
<p><b>OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority()</b> and <b>OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority()</b> get and set the policyAuthority field of the structure. Both routines act on internal pointers of the structure and must not be freed by the application.</p>
<p>An <b>OSSL_IETF_ATTR_SYNTAX</b> object also holds a sequence of values. <b>OSSL_IETF_ATTR_SYNTAX_get_value_num()</b> returns the number of values in the sequence. <b>OSSL_IETF_ATTR_SYNTAX_add1_value()</b>, adds a copy of <i>data</i> of a specified <i>type</i> to the sequence. The caller should free the <i>data</i> after use.</p>
<p><b>OSSL_IETF_ATTR_SYNTAX_get0_value()</b> will return the value and a specific index <i>ind</i> in the sequence or NULL on error. If <i>type</i> is not NULL, the type of the value will be written to this location.</p>
<p>The <i>type</i> of the values stored in the <b>OSSL_IETF_ATTR_SYNTAX</b> value sequence is one of the following:</p>
<dl> 
<dt>OSSL_IETFAS_OCTETS</dt> 
<dd>A pointer to an ASN1_OCTET_STRING</dd> 
<dt>OSSL_IETFAS_OID</dt> 
<dd>A pointer to an ASN1_OBJECT</dd> 
<dt>OSSL_IETFAS_STRING</dt> 
<dd>A pointer to an ASN1_UTF8STRING</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority()</b> returns an pointer to a <b>GENERAL_NAMES</b> structure or <b>NULL</b> if the policy authority has not been set.</p>
<p><b>OSSL_IETF_ATTR_SYNTAX_get_value_num()</b> returns the number of entries in the value sequence or -1 on error.</p>
<p><b>OSSL_IETF_ATTR_SYNTAX_get0_value()</b> returns a pointer to the value at the given index or NULL if the index is out of range.</p>
<p><b>OSSL_IETF_ATTR_SYNTAX_add1_value()</b> returns 1 on success and 0 on failure.</p> <h2>HISTORY</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX_get0_policyAuthority()</b>, <b>OSSL_IETF_ATTR_SYNTAX_set0_policyAuthority()</b>, <b>OSSL_IETF_ATTR_SYNTAX_get_value_num()</b>, <b>OSSL_IETF_ATTR_SYNTAX_get0_value()</b>, and <b>OSSL_IETF_ATTR_SYNTAX_add1_value()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
