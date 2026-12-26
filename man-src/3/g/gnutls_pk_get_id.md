---

title: "gnutls_pk_get_id(3)"
name: "gnutls_pk_get_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pk_get_id/"
description: "gnutls_pk_get_id – API function"
---

<p>gnutls_pk_get_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_pk_algorithm_t gnutls_pk_get_id(const char * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * name</dt> 
<dd>is a string containing a public key algorithm name.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a string to a <b>gnutls_pk_algorithm_t</b> value. The names are compared in a case insensitive way. For example, gnutls_pk_get_id(&quot;RSA&quot;) will return <b>GNUTLS_PK_RSA</b>.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_pk_algorithm_t</b> id of the specified public key algorithm string, or <b>GNUTLS_PK_UNKNOWN</b> on failures.</p> <h2>SINCE</h2>
<p>2.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
