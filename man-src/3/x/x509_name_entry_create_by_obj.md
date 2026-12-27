---
title: "X509_NAME_ENTRY_create_by_OBJ(3)"
name: "x509_name_entry_create_by_obj"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_name_entry_create_by_obj/"
description: "X509_NAME_ENTRY_get_object, X509_NAME_ENTRY_get_data, X509_NAME_ENTRY_set_object, X509_NAME_ENTRY_set_data, X509_NAME_ENTRY_create_by_txt, X509_NAME_ENTRY_create_by_NID, X509_NAME_ENTRY_create_by_OBJ – X509_NAME_ENTRY utility functions"
---

<p>X509_NAME_ENTRY_get_object, X509_NAME_ENTRY_get_data, X509_NAME_ENTRY_set_object, X509_NAME_ENTRY_set_data, X509_NAME_ENTRY_create_by_txt, X509_NAME_ENTRY_create_by_NID, X509_NAME_ENTRY_create_by_OBJ – X509_NAME_ENTRY utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 const ASN1_OBJECT *X509_NAME_ENTRY_get_object(const X509_NAME_ENTRY *ne);
 const ASN1_STRING *X509_NAME_ENTRY_get_data(const X509_NAME_ENTRY *ne);
 int X509_NAME_ENTRY_set_object(X509_NAME_ENTRY *ne, const ASN1_OBJECT *obj);
 int X509_NAME_ENTRY_set_data(X509_NAME_ENTRY *ne, int type,
                              const unsigned char *bytes, int len);
 X509_NAME_ENTRY *X509_NAME_ENTRY_create_by_txt(X509_NAME_ENTRY **ne, const char *field,
                                                int type, const unsigned char *bytes,
                                                int len);
 X509_NAME_ENTRY *X509_NAME_ENTRY_create_by_NID(X509_NAME_ENTRY **ne, int nid,
                                                int type, const unsigned char *bytes,
                                                int len);
 X509_NAME_ENTRY *X509_NAME_ENTRY_create_by_OBJ(X509_NAME_ENTRY **ne,
                                                const ASN1_OBJECT *obj, int type,
                                                const unsigned char *bytes, int len);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_NAME_ENTRY_get_object()</b> retrieves the field name of <b>ne</b> in an <b>ASN1_OBJECT</b> structure.</p>
<p><b>X509_NAME_ENTRY_get_data()</b> retrieves the field value of <b>ne</b> in an <b>ASN1_STRING</b> structure.</p>
<p><b>X509_NAME_ENTRY_set_object()</b> sets the field name of <b>ne</b> to <b>obj</b>.</p>
<p><b>X509_NAME_ENTRY_set_data()</b> sets the field value of <b>ne</b> to string type <b>type</b> and value determined by <b>bytes</b> and <b>len</b>.</p>
<p><b>X509_NAME_ENTRY_create_by_txt()</b>, <b>X509_NAME_ENTRY_create_by_NID()</b> and <b>X509_NAME_ENTRY_create_by_OBJ()</b> create and return an <b>X509_NAME_ENTRY</b> structure.</p> <h2>NOTES</h2>
<p><b>X509_NAME_ENTRY_get_object()</b> and <b>X509_NAME_ENTRY_get_data()</b> can be used to examine an <b>X509_NAME_ENTRY</b> function as returned by <b>X509_NAME_get_entry()</b> for example.</p>
<p><b>X509_NAME_ENTRY_create_by_txt()</b>, <b>X509_NAME_ENTRY_create_by_OBJ()</b>, <b>X509_NAME_ENTRY_create_by_NID()</b> and <b>X509_NAME_ENTRY_set_data()</b> are seldom used in practice because <b>X509_NAME_ENTRY</b> structures are almost always part of <b>X509_NAME</b> structures and the corresponding <b>X509_NAME</b> functions are typically used to create and add new entries in a single operation.</p>
<p>The arguments of these functions support similar options to the similarly named ones of the corresponding <b>X509_NAME</b> functions such as <b>X509_NAME_add_entry_by_txt()</b>. So for example <b>type</b> can be set to <b>MBSTRING_ASC</b> but in the case of <b>X509_set_data()</b> the field name must be set first so the relevant field information can be looked up internally.</p> <h2>RETURN VALUES</h2>
<p><b>X509_NAME_ENTRY_get_object()</b> returns an internal pointer to a valid <b>ASN1_OBJECT</b> structure if it is set, or NULL if an error occurred.</p>
<p><b>X509_NAME_ENTRY_get_data()</b> returns an internal pointer to a valid <b>ASN1_STRING</b> structure if it is set, or NULL if an error occurred.</p>
<p><b>X509_NAME_ENTRY_set_object()</b> and <b>X509_NAME_ENTRY_set_data()</b> return 1 on success or 0 on error.</p>
<p><b>X509_NAME_ENTRY_create_by_txt()</b>, <b>X509_NAME_ENTRY_create_by_NID()</b> and <b>X509_NAME_ENTRY_create_by_OBJ()</b> return a valid <b>X509_NAME_ENTRY</b> on success or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>d2i_X509_NAME</b>(3), <b>OBJ_nid2obj</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
