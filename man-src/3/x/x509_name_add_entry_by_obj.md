---
title: "X509_NAME_add_entry_by_OBJ(3)"
name: "x509_name_add_entry_by_obj"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_name_add_entry_by_obj/"
description: "X509_NAME_add_entry_by_txt, X509_NAME_add_entry_by_OBJ, X509_NAME_add_entry_by_NID, X509_NAME_add_entry, X509_NAME_delete_entry – X509_NAME modification functions"
---

<p>X509_NAME_add_entry_by_txt, X509_NAME_add_entry_by_OBJ, X509_NAME_add_entry_by_NID, X509_NAME_add_entry, X509_NAME_delete_entry – X509_NAME modification functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_NAME_add_entry_by_txt(X509_NAME *name, const char *field, int type,
                                const unsigned char *bytes, int len, int loc, int set);
 int X509_NAME_add_entry_by_OBJ(X509_NAME *name, const ASN1_OBJECT *obj, int type,
                                const unsigned char *bytes, int len, int loc, int set);
 int X509_NAME_add_entry_by_NID(X509_NAME *name, int nid, int type,
                                const unsigned char *bytes, int len, int loc, int set);
 int X509_NAME_add_entry(X509_NAME *name, const X509_NAME_ENTRY *ne, int loc, int set);
 X509_NAME_ENTRY *X509_NAME_delete_entry(X509_NAME *name, int loc);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_NAME_add_entry_by_txt()</b>, <b>X509_NAME_add_entry_by_OBJ()</b> and <b>X509_NAME_add_entry_by_NID()</b> add a field whose name is defined by a string <b>field</b>, an object <b>obj</b> or a NID <b>nid</b> respectively. The field value to be added is in <b>bytes</b> of length <b>len</b>. If <b>len</b> is -1 then the field length is calculated internally using strlen(bytes).</p>
<p>The type of field is determined by <b>type</b> which can either be a definition of the type of <b>bytes</b> (such as <b>MBSTRING_ASC</b>) or a standard ASN1 type (such as <b>V_ASN1_IA5STRING</b>). The new entry is added to a position determined by <b>loc</b> and <b>set</b>.</p>
<p><b>X509_NAME_add_entry()</b> adds a copy of <b>X509_NAME_ENTRY</b> structure <b>ne</b> to <b>name</b>. The new entry is added to a position determined by <b>loc</b> and <b>set</b>. Since a copy of <b>ne</b> is added <b>ne</b> must be freed up after the call.</p>
<p><b>X509_NAME_delete_entry()</b> deletes an entry from <b>name</b> at position <b>loc</b>. The deleted entry is returned and must be freed up.</p> <h2>NOTES</h2>
<p>The use of string types such as <b>MBSTRING_ASC</b> or <b>MBSTRING_UTF8</b> is strongly recommended for the <b>type</b> parameter. This allows the internal code to correctly determine the type of the field and to apply length checks according to the relevant standards. This is done using <b>ASN1_STRING_set_by_NID()</b>.</p>
<p>If instead an ASN1 type is used no checks are performed and the supplied data in <b>bytes</b> is used directly.</p>
<p>In <b>X509_NAME_add_entry_by_txt()</b> the <b>field</b> string represents the field name using OBJ_txt2obj(field, 0).</p>
<p>The <b>loc</b> and <b>set</b> parameters determine where a new entry should be added. For almost all applications <b>loc</b> can be set to -1 and <b>set</b> to 0. This adds a new entry to the end of <b>name</b> as a single valued RelativeDistinguishedName (RDN).</p>
<p><b>loc</b> actually determines the index where the new entry is inserted: if it is -1 it is appended.</p>
<p><b>set</b> determines how the new type is added. If it is zero a new RDN is created.</p>
<p>If <b>set</b> is -1 or 1 it is added as a new set member to the previous or next RDN structure, respectively. This will then become part of a multi-valued RDN (containing a set of AVAs). Since multi-valued RDNs are very rarely used <b>set</b> typically will be zero.</p> <h2>RETURN VALUES</h2>
<p><b>X509_NAME_add_entry_by_txt()</b>, <b>X509_NAME_add_entry_by_OBJ()</b>, <b>X509_NAME_add_entry_by_NID()</b> and <b>X509_NAME_add_entry()</b> return 1 for success of 0 if an error occurred.</p>
<p><b>X509_NAME_delete_entry()</b> returns either the deleted <b>X509_NAME_ENTRY</b> structure or <b>NULL</b> if an error occurred.</p> <h2>EXAMPLES</h2>
<p>Create an <b>X509_NAME</b> structure:</p>
<p>&quot;C=UK, O=Disorganized Organization, CN=Joe Bloggs&quot;</p>

<pre> X509_NAME *nm;
 nm = X509_NAME_new();
 if (nm == NULL)
     /* Some error */
 if (!X509_NAME_add_entry_by_txt(nm, &quot;C&quot;, MBSTRING_ASC,
                                 &quot;UK&quot;, -1, -1, 0))
     /* Error */
 if (!X509_NAME_add_entry_by_txt(nm, &quot;O&quot;, MBSTRING_ASC,
                                 &quot;Disorganized Organization&quot;, -1, -1, 0))
     /* Error */
 if (!X509_NAME_add_entry_by_txt(nm, &quot;CN&quot;, MBSTRING_ASC,
                                 &quot;Joe Bloggs&quot;, -1, -1, 0))
     /* Error */
</pre> <h2>BUGS</h2>
<p><b>type</b> can still be set to <b>V_ASN1_APP_CHOOSE</b> to use a different algorithm to determine field types. Since this form does not understand multicharacter types, performs no length checks and can result in invalid field types its use is strongly discouraged.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>d2i_X509_NAME</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
