---

title: "gnutls_certificate_set_pin_function(3)"
name: "gnutls_certificate_set_pin_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_pin_function/"
description: "gnutls_certificate_set_pin_function – API function"
---

<p>gnutls_certificate_set_pin_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_pin_function(gnutls_certificate_credentials_t cred, gnutls_pin_callback_t fn, void * userdata);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_pin_callback_t fn</dt> 
<dd>A PIN callback</dd> 
<dt>void * userdata</dt> 
<dd>Data to be passed in the callback</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback function to be used when required to access a protected object. This function overrides any other global PIN functions.</p>
<p>Note that this function must be called right after initialization to have effect.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
