---
title: "dane_query_data(3)"
name: "dane_query_data"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_query_data/"
description: "dane_query_data – API function"
---

<p>dane_query_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_query_data(dane_query_t q, unsigned int idx, unsigned int * usage, unsigned int * type, unsigned int * match, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_query_t q</dt> 
<dd>The query result structure</dd> 
<dt>unsigned int idx</dt> 
<dd>The index of the query response.</dd> 
<dt>unsigned int * usage</dt> 
<dd>The certificate usage (see <b>dane_cert_usage_t</b>)</dd> 
<dt>unsigned int * type</dt> 
<dd>The certificate type (see <b>dane_cert_type_t</b>)</dd> 
<dt>unsigned int * match</dt> 
<dd>The DANE matching type (see <b>dane_match_type_t</b>)</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>The DANE data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will provide the DANE data from the query response.</p> <h2>RETURNS</h2>
<p>On success, <b>DANE_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
