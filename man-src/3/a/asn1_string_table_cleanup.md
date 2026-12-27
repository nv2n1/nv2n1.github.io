---
title: "ASN1_STRING_TABLE_cleanup(3)"
name: "asn1_string_table_cleanup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_string_table_cleanup/"
description: "ASN1_STRING_TABLE, ASN1_STRING_TABLE_add, ASN1_STRING_TABLE_get, ASN1_STRING_TABLE_cleanup – ASN1_STRING_TABLE manipulation functions"
---

<p>ASN1_STRING_TABLE, ASN1_STRING_TABLE_add, ASN1_STRING_TABLE_get, ASN1_STRING_TABLE_cleanup – ASN1_STRING_TABLE manipulation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 typedef struct asn1_string_table_st ASN1_STRING_TABLE;
 int ASN1_STRING_TABLE_add(int nid, long minsize, long maxsize,
                           unsigned long mask, unsigned long flags);
 ASN1_STRING_TABLE *ASN1_STRING_TABLE_get(int nid);
 void ASN1_STRING_TABLE_cleanup(void);</code></pre><h2>DESCRIPTION</h2> <h3>Types</h3>
<p><b>ASN1_STRING_TABLE</b> is a table which holds string information (basically minimum size, maximum size, type and etc) for a NID object.</p> <h3>Functions</h3>
<p><b>ASN1_STRING_TABLE_add()</b> adds a new <b>ASN1_STRING_TABLE</b> item into the local ASN1 string table based on the <i>nid</i> along with other parameters.</p>
<p>If the item is already in the table, fields of <b>ASN1_STRING_TABLE</b> are updated (depending on the values of those parameters, e.g., <i>minsize</i> and <i>maxsize</i> &gt;= 0, <i>mask</i> and <i>flags</i> != 0). If the <i>nid</i> is standard, a copy of the standard <b>ASN1_STRING_TABLE</b> is created and updated with other parameters.</p>
<p><b>ASN1_STRING_TABLE_get()</b> searches for an <b>ASN1_STRING_TABLE</b> item based on <i>nid</i>. It will search the local table first, then the standard one.</p>
<p><b>ASN1_STRING_TABLE_cleanup()</b> frees all <b>ASN1_STRING_TABLE</b> items added by <b>ASN1_STRING_TABLE_add()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_STRING_TABLE_add()</b> returns 1 on success, 0 if an error occurred.</p>
<p><b>ASN1_STRING_TABLE_get()</b> returns a valid <b>ASN1_STRING_TABLE</b> structure or NULL if nothing is found.</p>
<p><b>ASN1_STRING_TABLE_cleanup()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
