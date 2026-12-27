---
title: "dane_raw_tlsa(3)"
name: "dane_raw_tlsa"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_raw_tlsa/"
description: "dane_raw_tlsa – API function"
---

<p>dane_raw_tlsa – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_raw_tlsa(dane_state_t s, dane_query_t * r, char *const * dane_data, const int * dane_data_len, int secure, int bogus);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_state_t s</dt> 
<dd>The DANE state structure</dd> 
<dt>dane_query_t * r</dt> 
<dd>A structure to place the result</dd> 
<dt>char *const * dane_data</dt> 
<dd>array of DNS rdata items, terminated with a NULL pointer; caller must guarantee that the referenced data remains valid until <b>dane_query_deinit()</b> is called.</dd> 
<dt>const int * dane_data_len</dt> 
<dd>the length n bytes of the dane_data items</dd> 
<dt>int secure</dt> 
<dd>true if the result is validated securely, false if validation failed or the domain queried has no security info</dd> 
<dt>int bogus</dt> 
<dd>if the result was not secure (secure = 0) due to a security failure, and the result is due to a security failure, bogus is true.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will fill in the TLSA (DANE) structure from the given raw DNS record data. The <i>dane_data</i> must be valid during the lifetime of the query.</p> <h2>RETURNS</h2>
<p>On success, <b>DANE_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
