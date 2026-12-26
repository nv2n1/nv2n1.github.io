---

title: "gnutls_load_file(3)"
name: "gnutls_load_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_load_file/"
description: "gnutls_load_file – API function"
---

<p>gnutls_load_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_load_file(const char * filename, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * filename</dt> 
<dd>the name of the file to load</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>Where the file will be stored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will load a file into a datum. The data are zero terminated but the terminating null is not included in length. The returned data are allocated using <b>gnutls_malloc()</b>.</p>
<p>Note that this function is not designed for reading sensitive materials, such as private keys, on practical applications. When the reading fails in the middle, the partially loaded content might remain on memory.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p>
<p>Since 3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
