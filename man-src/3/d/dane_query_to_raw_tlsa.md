---
title: "dane_query_to_raw_tlsa(3)"
name: "dane_query_to_raw_tlsa"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_query_to_raw_tlsa/"
description: "dane_query_to_raw_tlsa – API function"
---

<p>dane_query_to_raw_tlsa – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_query_to_raw_tlsa(dane_query_t q, unsigned int * data_entries, char *** dane_data, int ** dane_data_len, int * secure, int * bogus);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_query_t q</dt> 
<dd>The query result structure</dd> 
<dt>unsigned int * data_entries</dt> 
<dd>Pointer set to the number of entries in the query</dd> 
<dt>char *** dane_data</dt> 
<dd>Pointer to contain an array of DNS rdata items, terminated with a NULL pointer; caller must guarantee that the referenced data remains valid until <b>dane_query_deinit()</b> is called.</dd> 
<dt>int ** dane_data_len</dt> 
<dd>Pointer to contain the length n bytes of the dane_data items</dd> 
<dt>int * secure</dt> 
<dd>Pointer set true if the result is validated securely, false if validation failed or the domain queried has no security info</dd> 
<dt>int * bogus</dt> 
<dd>Pointer set true if the result was not secure due to a security failure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will provide the DANE data from the query response.</p>
<p>The pointers dane_data and dane_data_len are allocated with <b>gnutls_malloc()</b> to contain the data from the query result structure (individual <br/> <i>dane_data</i> items simply point to the original data and are not allocated separately). The returned <i>dane_data</i> are only valid during the lifetime of <i>q</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>DANE_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
