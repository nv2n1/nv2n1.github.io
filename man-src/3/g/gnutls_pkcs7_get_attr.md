---
title: "gnutls_pkcs7_get_attr(3)"
name: "gnutls_pkcs7_get_attr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_attr/"
description: "gnutls_pkcs7_get_attr – API function"
---

<p>gnutls_pkcs7_get_attr – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_get_attr(gnutls_pkcs7_attrs_t list, unsigned idx, char ** oid, gnutls_datum_t * data, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_attrs_t list</dt> 
<dd>A list of existing attributes or <b>NULL</b> for the first one</dd> 
<dt>unsigned idx</dt> 
<dd>the index of the attribute to get</dd> 
<dt>char ** oid</dt> 
<dd>the OID of the attribute (read-only)</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>the raw data of the attribute</dd> 
<dt>unsigned flags</dt> 
<dd>zero or <b>GNUTLS_PKCS7_ATTR_ENCODE_OCTET_STRING</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will get a PKCS <b>7</b> attribute from the provided list. The OID is a constant string, but data will be allocated and must be deinitialized by the caller.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned if there are no data in the current index.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
