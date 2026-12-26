---

title: "gnutls_pkcs11_obj_flags_get_str(3)"
name: "gnutls_pkcs11_obj_flags_get_str"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_flags_get_str/"
description: "gnutls_pkcs11_obj_flags_get_str – API function"
---

<p>gnutls_pkcs11_obj_flags_get_str – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
char * gnutls_pkcs11_obj_flags_get_str(unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int flags</dt> 
<dd>holds the flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function given an or-sequence of <b>GNUTLS_PKCS11_OBJ_FLAG_MARK</b>, will return an allocated string with its description. The string needs to be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>If flags is zero <b>NULL</b> is returned, otherwise an allocated string.</p> <h2>SINCE</h2>
<p>3.3.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
