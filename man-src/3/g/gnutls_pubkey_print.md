---

title: "gnutls_pubkey_print(3)"
name: "gnutls_pubkey_print"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_print/"
description: "gnutls_pubkey_print – API function"
---

<p>gnutls_pubkey_print – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_print(gnutls_pubkey_t pubkey, gnutls_certificate_print_formats_t format, gnutls_datum_t * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t pubkey</dt> 
<dd>The data to be printed</dd> 
<dt>gnutls_certificate_print_formats_t format</dt> 
<dd>Indicate the format to use</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>Newly allocated datum with null terminated string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will pretty print public key information, suitable for display to a human.</p>
<p>Only <b>GNUTLS_CRT_PRINT_FULL</b> and <b>GNUTLS_CRT_PRINT_FULL_NUMBERS</b> are implemented.</p>
<p>The output <i>out</i> needs to be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
