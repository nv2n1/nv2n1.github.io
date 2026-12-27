---
title: "gnutls_idna_reverse_map(3)"
name: "gnutls_idna_reverse_map"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_idna_reverse_map/"
description: "gnutls_idna_reverse_map – API function"
---

<p>gnutls_idna_reverse_map – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_idna_reverse_map(const char * input, unsigned ilen, gnutls_datum_t * out, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * input</dt> 
<dd>contain the ACE (IDNA) formatted domain name</dd> 
<dt>unsigned ilen</dt> 
<dd>the length of the provided string</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>the result in an null-terminated allocated UTF-8 string</dd> 
<dt>unsigned flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert an ACE (ASCII-encoded) domain name to a UTF-8 domain name.</p>
<p>If GnuTLS is compiled without IDNA support, then this function will return <b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b>.</p>
<p>Note also, that this function will return an empty string if an empty string is provided as input.</p> <h2>RETURNS</h2>
<p>A negative error code on error, or 0 on success.</p> <h2>SINCE</h2>
<p>3.5.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
