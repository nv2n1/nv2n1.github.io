---

title: "gnutls_tpm_privkey_delete(3)"
name: "gnutls_tpm_privkey_delete"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_tpm_privkey_delete/"
description: "gnutls_tpm_privkey_delete – API function"
---

<p>gnutls_tpm_privkey_delete – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/tpm.h&gt;
int gnutls_tpm_privkey_delete(const char * url, const char * srk_password);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>the URL describing the key</dd> 
<dt>const char * srk_password</dt> 
<dd>a password for the SRK key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will unregister the private key from the TPM chip.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
