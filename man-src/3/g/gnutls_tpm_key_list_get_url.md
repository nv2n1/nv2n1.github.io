---

title: "gnutls_tpm_key_list_get_url(3)"
name: "gnutls_tpm_key_list_get_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_tpm_key_list_get_url/"
description: "gnutls_tpm_key_list_get_url – API function"
---

<p>gnutls_tpm_key_list_get_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/tpm.h&gt;
int gnutls_tpm_key_list_get_url(gnutls_tpm_key_list_t list, unsigned int idx, char ** url, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_tpm_key_list_t list</dt> 
<dd>a list of the keys</dd> 
<dt>unsigned int idx</dt> 
<dd>The index of the key (starting from zero)</dd> 
<dt>char ** url</dt> 
<dd>The URL to be returned</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return for each given index a URL of the corresponding key. If the provided index is out of bounds then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
