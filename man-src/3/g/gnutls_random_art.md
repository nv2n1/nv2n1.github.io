---

title: "gnutls_random_art(3)"
name: "gnutls_random_art"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_random_art/"
description: "gnutls_random_art – API function"
---

<p>gnutls_random_art – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_random_art(gnutls_random_art_t type, const char * key_type, unsigned int key_size, void * fpr, size_t fpr_size, gnutls_datum_t * art);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_random_art_t type</dt> 
<dd>The type of the random art (for now only <b>GNUTLS_RANDOM_ART_OPENSSH</b> is supported)</dd> 
<dt>const char * key_type</dt> 
<dd>The type of the key (RSA, DSA etc.)</dd> 
<dt>unsigned int key_size</dt> 
<dd>The size of the key in bits</dd> 
<dt>void * fpr</dt> 
<dd>The fingerprint of the key</dd> 
<dt>size_t fpr_size</dt> 
<dd>The size of the fingerprint</dd> 
<dt>gnutls_datum_t * art</dt> 
<dd>The returned random art</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert a given fingerprint to an &quot;artistic&quot; image. The returned image is allocated using <b>gnutls_malloc()</b>, is null-terminated but art-&gt;size will not account the terminating null.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
