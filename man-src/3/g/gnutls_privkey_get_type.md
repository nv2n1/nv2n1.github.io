---

title: "gnutls_privkey_get_type(3)"
name: "gnutls_privkey_get_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_get_type/"
description: "gnutls_privkey_get_type – API function"
---

<p>gnutls_privkey_get_type – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
gnutls_privkey_type_t gnutls_privkey_get_type(gnutls_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>should contain a <b>gnutls_privkey_t</b> type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the type of the private key. This is actually the type of the subsystem used to set this private key.</p> <h2>RETURNS</h2>
<p>a member of the <b>gnutls_privkey_type_t</b> enumeration on success, or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
