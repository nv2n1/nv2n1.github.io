---

title: "gnutls_pem_base64_encode(3)"
name: "gnutls_pem_base64_encode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pem_base64_encode/"
description: "gnutls_pem_base64_encode – API function"
---

<p>gnutls_pem_base64_encode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_pem_base64_encode(const char * msg, const gnutls_datum_t * data, char * result, size_t * result_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * msg</dt> 
<dd>is a message to be put in the header (may be <b>NULL</b>)</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>contain the raw data</dd> 
<dt>char * result</dt> 
<dd>the place where base64 data will be copied</dd> 
<dt>size_t * result_size</dt> 
<dd>holds the size of the result</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given data to printable data, using the base64 encoding. This is the encoding used in PEM messages.</p>
<p>The output string will be null terminated, although the output size will not include the terminating null.</p> <h2>RETURNS</h2>
<p>On success <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> is returned if the buffer given is not long enough, or 0 on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
